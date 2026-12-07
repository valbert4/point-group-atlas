# 2D7h (2D_7h): data/json/2D7h.json as a Python dict of SymPy values.
# Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors).
from sympy import I, Rational, S, exp, pi

o3d = {
    'character_table': {
        'class_count': 17,
        'classes': [
            {
                'ambivalent': True,
                'bar': False,
                'base_class': 'E',
                'centralizer_order': 56,
                'display': 'E',
                'element_order': 1,
                'id': 'E',
                'inverse_class': 'E',
                'label': 'E',
                'power_map': 'E',
                'power_maps': {'2': 'E', '7': 'E'},
                'size': 1,
                'su2_turn': [0, 1]
            },
            {
                'ambivalent': True,
                'bar': True,
                'base_class': 'E',
                'centralizer_order': 56,
                'display': '\\bar{E}',
                'element_order': 2,
                'id': 'bE',
                'inverse_class': 'bE',
                'label': 'bar E',
                'power_map': 'E',
                'power_maps': {'2': 'E', '7': 'bE'},
                'size': 1,
                'su2_turn': [1, 1]
            },
            {
                'ambivalent': True,
                'bar': False,
                'base_class': 'C7',
                'centralizer_order': 28,
                'display': '2C_{7}',
                'element_order': 14,
                'id': 'C7',
                'inverse_class': 'C7',
                'label': '2C_7',
                'power_map': 'C72',
                'power_maps': {'2': 'C72', '7': 'bE'},
                'size': 2,
                'su2_turn': [1, 7]
            },
            {
                'ambivalent': True,
                'bar': True,
                'base_class': 'C7',
                'centralizer_order': 28,
                'display': '2\\bar{C}_{7}',
                'element_order': 7,
                'id': 'bC7',
                'inverse_class': 'bC7',
                'label': 'bar 2C_7',
                'power_map': 'C72',
                'power_maps': {'2': 'C72', '7': 'E'},
                'size': 2,
                'su2_turn': [8, 7]
            },
            {
                'ambivalent': True,
                'bar': False,
                'base_class': 'C72',
                'centralizer_order': 28,
                'display': '2C_{7}^{2}',
                'element_order': 7,
                'id': 'C72',
                'inverse_class': 'C72',
                'label': '2C_7^2',
                'power_map': 'bC73',
                'power_maps': {'2': 'bC73', '7': 'E'},
                'size': 2,
                'su2_turn': [2, 7]
            },
            {
                'ambivalent': True,
                'bar': True,
                'base_class': 'C72',
                'centralizer_order': 28,
                'display': '2\\bar{C}_{7}^{2}',
                'element_order': 14,
                'id': 'bC72',
                'inverse_class': 'bC72',
                'label': 'bar 2C_7^2',
                'power_map': 'bC73',
                'power_maps': {'2': 'bC73', '7': 'bE'},
                'size': 2,
                'su2_turn': [9, 7]
            },
            {
                'ambivalent': True,
                'bar': False,
                'base_class': 'C73',
                'centralizer_order': 28,
                'display': '2C_{7}^{3}',
                'element_order': 14,
                'id': 'C73',
                'inverse_class': 'C73',
                'label': '2C_7^3',
                'power_map': 'bC7',
                'power_maps': {'2': 'bC7', '7': 'bE'},
                'size': 2,
                'su2_turn': [3, 7]
            },
            {
                'ambivalent': True,
                'bar': True,
                'base_class': 'C73',
                'centralizer_order': 28,
                'display': '2\\bar{C}_{7}^{3}',
                'element_order': 7,
                'id': 'bC73',
                'inverse_class': 'bC73',
                'label': 'bar 2C_7^3',
                'power_map': 'bC7',
                'power_maps': {'2': 'bC7', '7': 'E'},
                'size': 2,
                'su2_turn': [10, 7]
            },
            {
                'ambivalent': True,
                'bar': False,
                'base_class': 'C2',
                'centralizer_order': 4,
                'display': '14C_{2}',
                'element_order': 4,
                'id': 'C2',
                'inverse_class': 'C2',
                'label': '14C_2',
                'power_map': 'bE',
                'power_maps': {'2': 'bE', '7': 'C2'},
                'size': 14,
                'su2_turn': [1, 2]
            },
            {
                'ambivalent': True,
                'bar': False,
                'base_class': 'sh',
                'centralizer_order': 28,
                'display': '2\\sigma_{h}',
                'element_order': 4,
                'id': 'sh',
                'inverse_class': 'sh',
                'label': '2sigma_h',
                'power_map': 'bE',
                'power_maps': {'2': 'bE', '7': 'sh'},
                'size': 2,
                'su2_turn': [1, 2]
            },
            {
                'ambivalent': True,
                'bar': False,
                'base_class': 'S7',
                'centralizer_order': 28,
                'display': '2S_{7}',
                'element_order': 28,
                'id': 'S7',
                'inverse_class': 'S7',
                'label': '2S_7',
                'power_map': 'bC72',
                'power_maps': {'2': 'bC72', '7': 'sh'},
                'size': 2,
                'su2_turn': [23, 14]
            },
            {
                'ambivalent': True,
                'bar': True,
                'base_class': 'S7',
                'centralizer_order': 28,
                'display': '2\\bar{S}_{7}',
                'element_order': 28,
                'id': 'bS7',
                'inverse_class': 'bS7',
                'label': 'bar 2S_7',
                'power_map': 'bC72',
                'power_maps': {'2': 'bC72', '7': 'sh'},
                'size': 2,
                'su2_turn': [9, 14]
            },
            {
                'ambivalent': True,
                'bar': False,
                'base_class': 'S75',
                'centralizer_order': 28,
                'display': '2S_{7}^{5}',
                'element_order': 28,
                'id': 'S75',
                'inverse_class': 'S75',
                'label': '2S_7^5',
                'power_map': 'C73',
                'power_maps': {'2': 'C73', '7': 'sh'},
                'size': 2,
                'su2_turn': [3, 14]
            },
            {
                'ambivalent': True,
                'bar': True,
                'base_class': 'S75',
                'centralizer_order': 28,
                'display': '2\\bar{S}_{7}^{5}',
                'element_order': 28,
                'id': 'bS75',
                'inverse_class': 'bS75',
                'label': 'bar 2S_7^5',
                'power_map': 'C73',
                'power_maps': {'2': 'C73', '7': 'sh'},
                'size': 2,
                'su2_turn': [17, 14]
            },
            {
                'ambivalent': True,
                'bar': False,
                'base_class': 'S73',
                'centralizer_order': 28,
                'display': '2S_{7}^{3}',
                'element_order': 28,
                'id': 'S73',
                'inverse_class': 'S73',
                'label': '2S_7^3',
                'power_map': 'C7',
                'power_maps': {'2': 'C7', '7': 'sh'},
                'size': 2,
                'su2_turn': [27, 14]
            },
            {
                'ambivalent': True,
                'bar': True,
                'base_class': 'S73',
                'centralizer_order': 28,
                'display': '2\\bar{S}_{7}^{3}',
                'element_order': 28,
                'id': 'bS73',
                'inverse_class': 'bS73',
                'label': 'bar 2S_7^3',
                'power_map': 'C7',
                'power_maps': {'2': 'C7', '7': 'sh'},
                'size': 2,
                'su2_turn': [13, 14]
            },
            {
                'ambivalent': True,
                'bar': False,
                'base_class': 'sv',
                'centralizer_order': 4,
                'display': '14\\sigma_{v}',
                'element_order': 4,
                'id': 'sv',
                'inverse_class': 'sv',
                'label': '14sigma_v',
                'power_map': 'bE',
                'power_maps': {'2': 'bE', '7': 'sv'},
                'size': 14,
                'su2_turn': [1, 2]
            }
        ],
        'irreps': [
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(2,1),
                    Rational(-2,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    Rational(0,1),
                    Rational(0,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(2,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(-2,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                    Rational(0,1)
                ],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E_{1/2}',
                'frobenius_schur': -1,
                'id': 'E1h',
                'image': '2D_14',
                'kernel': 'n00',
                'label': 'E_1/2',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [[Rational(-1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(4,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,7)))]
                        ],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,7)))]
                        ],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(2,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,7)))]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28)))
                            ],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28)))
                            ],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,28)))],
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,28)))],
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28)))
                            ]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,28)))]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,28)))]
                        ],
                        [[Rational(0,1), Rational(-1,1)], [Rational(1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(1,1)], [Rational(-1,1), Rational(0,1)]],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(4,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,7)))],
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,7)))],
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(2,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                            ],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)]
                        ]
                    ],
                    'construction': {
                        'method': 'wigner',
                        'note': 'D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity',
                        'parity': '+1',
                        'twoJ': 1,
                        'twoM': [-1, 1]
                    },
                    'dim': 2,
                    'unitary': True
                },
                'mulliken': 'E_1/2',
                'pair_label': None,
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(2,1),
                    Rational(-2,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    Rational(0,1),
                    Rational(0,1),
                    (Rational(-2,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(2,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                    Rational(0,1)
                ],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E_{3/2}',
                'frobenius_schur': -1,
                'id': 'E3h',
                'image': '2D_14',
                'kernel': 'n00',
                'label': 'E_3/2',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [[Rational(-1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(2,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(4,7)))]
                        ],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,7)))]
                        ],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28)))
                            ],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28)))
                            ],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,28)))],
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,28)))],
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28)))
                            ]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,28)))]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))]
                        ],
                        [[Rational(0,1), Rational(-1,1)], [Rational(1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(1,1)], [Rational(-1,1), Rational(0,1)]],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,7)))],
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,7)))],
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                            ],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(4,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(2,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)]
                        ]
                    ],
                    'construction': {
                        'method': 'wigner',
                        'note': 'D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity',
                        'parity': '+1',
                        'twoJ': 3,
                        'twoM': [-3, 3]
                    },
                    'dim': 2,
                    'unitary': True
                },
                'mulliken': 'E_3/2',
                'pair_label': None,
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(2,1),
                    Rational(-2,1),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    Rational(0,1),
                    Rational(0,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(-2,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(2,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28))),
                    Rational(0,1)
                ],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E_{5/2}',
                'frobenius_schur': -1,
                'id': 'E5h',
                'image': '2D_14',
                'kernel': 'n00',
                'label': 'E_5/2',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [[Rational(-1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,7)))]
                        ],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(2,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(4,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,7)))]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28)))
                            ],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28)))
                            ],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,28)))],
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,28)))],
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28)))
                            ]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,28)))]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))]
                        ],
                        [[Rational(0,1), Rational(-1,1)], [Rational(1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(1,1)], [Rational(-1,1), Rational(0,1)]],
                        [
                            [
                                Rational(0,1),
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                            ],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(4,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(2,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,7)))],
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,7)))],
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ]
                        ]
                    ],
                    'construction': {
                        'method': 'wigner',
                        'note': 'D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity',
                        'parity': '+1',
                        'twoJ': 5,
                        'twoM': [-5, 5]
                    },
                    'dim': 2,
                    'unitary': True
                },
                'mulliken': 'E_5/2',
                'pair_label': None,
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(2,1),
                    Rational(-2,1),
                    Rational(-2,1),
                    Rational(2,1),
                    Rational(2,1),
                    Rational(-2,1),
                    Rational(-2,1),
                    Rational(2,1),
                    Rational(0,1),
                    Rational(0,1),
                    Rational(0,1),
                    Rational(0,1),
                    Rational(0,1),
                    Rational(0,1),
                    Rational(0,1),
                    Rational(0,1),
                    Rational(0,1)
                ],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E_{7/2}',
                'frobenius_schur': -1,
                'id': 'E7h',
                'image': '2D_2',
                'kernel': 'n05',
                'label': 'E_7/2',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [[Rational(-1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]],
                        [[Rational(-1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]],
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [[Rational(-1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]],
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [[Rational(-1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]],
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [[Rational(-1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]],
                        [[Rational(-1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]],
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [[Rational(-1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]],
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [[Rational(0,1), Rational(-1,1)], [Rational(1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(1,1)], [Rational(-1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(-1,1)], [Rational(1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(1,1)], [Rational(-1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(1,1)], [Rational(-1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(-1,1)], [Rational(1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(-1,1)], [Rational(1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(1,1)], [Rational(-1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(1,1)], [Rational(-1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(-1,1)], [Rational(1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(-1,1)], [Rational(1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(1,1)], [Rational(-1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(1,1)], [Rational(-1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(-1,1)], [Rational(1,1), Rational(0,1)]]
                    ],
                    'construction': {
                        'method': 'wigner',
                        'note': 'D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity',
                        'parity': '+1',
                        'twoJ': 7,
                        'twoM': [-7, 7]
                    },
                    'dim': 2,
                    'unitary': True
                },
                'mulliken': 'E_7/2',
                'pair_label': None,
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(2,1),
                    Rational(-2,1),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    Rational(0,1),
                    Rational(0,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(2,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(-2,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28))),
                    Rational(0,1)
                ],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E_{9/2}',
                'frobenius_schur': -1,
                'id': 'E9h',
                'image': '2D_14',
                'kernel': 'n00',
                'label': 'E_9/2',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [[Rational(-1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,7)))]
                        ],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(2,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(4,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,7)))]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,28)))],
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,28)))],
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28)))
                            ],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28)))
                            ],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,28)))]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28)))
                            ]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28)))
                            ]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))]
                        ],
                        [[Rational(0,1), Rational(-1,1)], [Rational(1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(1,1)], [Rational(-1,1), Rational(0,1)]],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,7)))],
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,7)))],
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(2,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(4,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                            ],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)]
                        ]
                    ],
                    'construction': {
                        'method': 'wigner',
                        'note': 'D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity',
                        'parity': '+1',
                        'twoJ': 9,
                        'twoM': [-9, 9]
                    },
                    'dim': 2,
                    'unitary': True
                },
                'mulliken': 'E_9/2',
                'pair_label': None,
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(2,1),
                    Rational(-2,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    Rational(0,1),
                    Rational(0,1),
                    (Rational(2,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(-2,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                    Rational(0,1)
                ],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E_{11/2}',
                'frobenius_schur': -1,
                'id': 'E11h',
                'image': '2D_14',
                'kernel': 'n00',
                'label': 'E_11/2',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [[Rational(-1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(2,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(4,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,7)))]
                        ],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,7)))]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,28)))],
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,28)))],
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28)))
                            ],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28)))
                            ],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,28)))]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28)))
                            ]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28)))
                            ]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))]
                        ],
                        [[Rational(0,1), Rational(-1,1)], [Rational(1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(1,1)], [Rational(-1,1), Rational(0,1)]],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(2,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(4,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                            ],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,7)))],
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,7)))],
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)]
                        ]
                    ],
                    'construction': {
                        'method': 'wigner',
                        'note': 'D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity',
                        'parity': '+1',
                        'twoJ': 11,
                        'twoM': [-11, 11]
                    },
                    'dim': 2,
                    'unitary': True
                },
                'mulliken': 'E_11/2',
                'pair_label': None,
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(2,1),
                    Rational(-2,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    Rational(0,1),
                    Rational(0,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(-2,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(2,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                    Rational(0,1)
                ],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E_{13/2}',
                'frobenius_schur': -1,
                'id': 'E13h',
                'image': '2D_14',
                'kernel': 'n00',
                'label': 'E_13/2',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [[Rational(-1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(4,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,7)))]
                        ],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(2,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,7)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,7)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,7)))]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,28)))],
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,28)))],
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28)))
                            ],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28)))
                            ],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,28)))]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,28)))]
                        ],
                        [
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28)))
                            ]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28)))
                            ]
                        ],
                        [[Rational(0,1), Rational(-1,1)], [Rational(1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(1,1)], [Rational(-1,1), Rational(0,1)]],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                            ],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(2,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,7)))],
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,7)))],
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,7)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(4,7)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)]
                        ]
                    ],
                    'construction': {
                        'method': 'wigner',
                        'note': 'D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity',
                        'parity': '+1',
                        'twoJ': 13,
                        'twoM': [-13, 13]
                    },
                    'dim': 2,
                    'unitary': True
                },
                'mulliken': 'E_13/2',
                'pair_label': None,
                'spinor': True
            }
        ],
        'vector_irreps': 'rotation/D7h#/character_table/irreps'
    },
    'clebsch_gordan': {
        'irreps': [
            'A1p',
            'A2p',
            'E1p',
            'E2p',
            'E3p',
            'A1pp',
            'A2pp',
            'E1pp',
            'E2pp',
            'E3pp',
            'E1h',
            'E3h',
            'E5h',
            'E7h',
            'E9h',
            'E11h',
            'E13h'
        ],
        'kind': 'table',
        'products': [
            {
                'a': 'A1p',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E11h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E13h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E11h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E13h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E13h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E13h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E11h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E13h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E13h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E11h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E13h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E13h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E13h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E13h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E11h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E13h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E11h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E13h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E11h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E13h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E11h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E13h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E13h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E13h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E13h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E13h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E11h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E13h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E13h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E13h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E11h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E13h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E1pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E1pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E2pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E11h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E2pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E13h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A1pp',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(-1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2pp',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E1pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E2pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E11h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A1pp',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(-1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2pp',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E13h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E2pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E2pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E1pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A1pp',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(-1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2pp',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E11h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E13h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E2pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A1pp',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(-1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2pp',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E1pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E11h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E2pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E13h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E2pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E11h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E1pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E13h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11h',
                'b': 'E11h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11h',
                'b': 'E13h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E1pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13h',
                'b': 'E13h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E1pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            }
        ],
        'vector_products': 'rotation/D7h#/clebsch_gordan/products'
    },
    'elements': {
        'count': 56,
        'ebar_index': 1,
        'identity_index': 0,
        'items': [
            {
                'bar': 0,
                'base': 0,
                'class_id': 'E',
                'class_label': 'E',
                'euler_sign': 1,
                'index': 0,
                'inverse': 0,
                'matrix': [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                'order': 1,
                'parity': 1,
                'su2_turn': [0, 1],
                'symbol': 'E'
            },
            {
                'bar': 1,
                'base': 0,
                'class_id': 'bE',
                'class_label': 'bar E',
                'euler_sign': -1,
                'index': 1,
                'inverse': 1,
                'matrix': [[Rational(-1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]],
                'order': 2,
                'parity': 1,
                'su2_turn': [1, 1],
                'symbol': 'bar E'
            },
            {
                'bar': 0,
                'base': 1,
                'class_id': 'C7',
                'class_label': '2C_7',
                'euler_sign': 1,
                'index': 2,
                'inverse': 4,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(4,7)))]
                ],
                'order': 14,
                'parity': 1,
                'su2_turn': [1, 7],
                'symbol': 'C_7'
            },
            {
                'bar': 1,
                'base': 1,
                'class_id': 'bC7',
                'class_label': 'bar 2C_7',
                'euler_sign': -1,
                'index': 3,
                'inverse': 5,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,7)))]
                ],
                'order': 7,
                'parity': 1,
                'su2_turn': [8, 7],
                'symbol': 'bar C_7'
            },
            {
                'bar': 0,
                'base': 2,
                'class_id': 'C7',
                'class_label': '2C_7',
                'euler_sign': 1,
                'index': 4,
                'inverse': 2,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,7)))]
                ],
                'order': 14,
                'parity': 1,
                'su2_turn': [13, 7],
                'symbol': 'C_7^6'
            },
            {
                'bar': 1,
                'base': 2,
                'class_id': 'bC7',
                'class_label': 'bar 2C_7',
                'euler_sign': -1,
                'index': 5,
                'inverse': 3,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,7)))]
                ],
                'order': 7,
                'parity': 1,
                'su2_turn': [6, 7],
                'symbol': 'bar C_7^6'
            },
            {
                'bar': 0,
                'base': 3,
                'class_id': 'C72',
                'class_label': '2C_7^2',
                'euler_sign': 1,
                'index': 6,
                'inverse': 8,
                'matrix': [
                    [
                        (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,7)))]
                ],
                'order': 7,
                'parity': 1,
                'su2_turn': [2, 7],
                'symbol': 'C_7^2'
            },
            {
                'bar': 1,
                'base': 3,
                'class_id': 'bC72',
                'class_label': 'bar 2C_7^2',
                'euler_sign': -1,
                'index': 7,
                'inverse': 9,
                'matrix': [
                    [
                        (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,7)))]
                ],
                'order': 14,
                'parity': 1,
                'su2_turn': [9, 7],
                'symbol': 'bar C_7^2'
            },
            {
                'bar': 0,
                'base': 4,
                'class_id': 'C72',
                'class_label': '2C_7^2',
                'euler_sign': 1,
                'index': 8,
                'inverse': 6,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                    ]
                ],
                'order': 7,
                'parity': 1,
                'su2_turn': [12, 7],
                'symbol': 'C_7^5'
            },
            {
                'bar': 1,
                'base': 4,
                'class_id': 'bC72',
                'class_label': 'bar 2C_7^2',
                'euler_sign': -1,
                'index': 9,
                'inverse': 7,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                    ]
                ],
                'order': 14,
                'parity': 1,
                'su2_turn': [5, 7],
                'symbol': 'bar C_7^5'
            },
            {
                'bar': 0,
                'base': 5,
                'class_id': 'C73',
                'class_label': '2C_7^3',
                'euler_sign': 1,
                'index': 10,
                'inverse': 12,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,7)))]
                ],
                'order': 14,
                'parity': 1,
                'su2_turn': [3, 7],
                'symbol': 'C_7^3'
            },
            {
                'bar': 1,
                'base': 5,
                'class_id': 'bC73',
                'class_label': 'bar 2C_7^3',
                'euler_sign': -1,
                'index': 11,
                'inverse': 13,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,7)))]
                ],
                'order': 7,
                'parity': 1,
                'su2_turn': [10, 7],
                'symbol': 'bar C_7^3'
            },
            {
                'bar': 0,
                'base': 6,
                'class_id': 'C73',
                'class_label': '2C_7^3',
                'euler_sign': 1,
                'index': 12,
                'inverse': 10,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(2,7)))]
                ],
                'order': 14,
                'parity': 1,
                'su2_turn': [11, 7],
                'symbol': 'C_7^4'
            },
            {
                'bar': 1,
                'base': 6,
                'class_id': 'bC73',
                'class_label': 'bar 2C_7^3',
                'euler_sign': -1,
                'index': 13,
                'inverse': 11,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,7)))]
                ],
                'order': 7,
                'parity': 1,
                'su2_turn': [4, 7],
                'symbol': 'bar C_7^4'
            },
            {
                'bar': 0,
                'base': 7,
                'class_id': 'C2',
                'class_label': '14C_2',
                'euler_sign': -1,
                'index': 14,
                'inverse': 15,
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))],
                    [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                ],
                'order': 4,
                'parity': 1,
                'su2_turn': [1, 2],
                'symbol': 'C_2'
            },
            {
                'bar': 1,
                'base': 7,
                'class_id': 'C2',
                'class_label': '14C_2',
                'euler_sign': 1,
                'index': 15,
                'inverse': 14,
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))],
                    [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                ],
                'order': 4,
                'parity': 1,
                'su2_turn': [3, 2],
                'symbol': 'bar C_2'
            },
            {
                'bar': 0,
                'base': 8,
                'class_id': 'C2',
                'class_label': '14C_2',
                'euler_sign': 1,
                'index': 16,
                'inverse': 17,
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))],
                    [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': 1,
                'su2_turn': [1, 2],
                'symbol': 'C_2'
            },
            {
                'bar': 1,
                'base': 8,
                'class_id': 'C2',
                'class_label': '14C_2',
                'euler_sign': -1,
                'index': 17,
                'inverse': 16,
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))],
                    [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': 1,
                'su2_turn': [3, 2],
                'symbol': 'bar C_2'
            },
            {
                'bar': 0,
                'base': 9,
                'class_id': 'C2',
                'class_label': '14C_2',
                'euler_sign': 1,
                'index': 18,
                'inverse': 19,
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))],
                    [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': 1,
                'su2_turn': [1, 2],
                'symbol': 'C_2'
            },
            {
                'bar': 1,
                'base': 9,
                'class_id': 'C2',
                'class_label': '14C_2',
                'euler_sign': -1,
                'index': 19,
                'inverse': 18,
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))],
                    [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': 1,
                'su2_turn': [3, 2],
                'symbol': 'bar C_2'
            },
            {
                'bar': 0,
                'base': 10,
                'class_id': 'C2',
                'class_label': '14C_2',
                'euler_sign': 1,
                'index': 20,
                'inverse': 21,
                'matrix': [
                    [
                        Rational(0,1),
                        (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28)))
                    ],
                    [(Rational(-1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': 1,
                'su2_turn': [1, 2],
                'symbol': 'C_2'
            },
            {
                'bar': 1,
                'base': 10,
                'class_id': 'C2',
                'class_label': '14C_2',
                'euler_sign': -1,
                'index': 21,
                'inverse': 20,
                'matrix': [
                    [
                        Rational(0,1),
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28)))
                    ],
                    [(Rational(1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': 1,
                'su2_turn': [3, 2],
                'symbol': 'bar C_2'
            },
            {
                'bar': 0,
                'base': 11,
                'class_id': 'C2',
                'class_label': '14C_2',
                'euler_sign': -1,
                'index': 22,
                'inverse': 23,
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,28)))],
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                        Rational(0,1)
                    ]
                ],
                'order': 4,
                'parity': 1,
                'su2_turn': [1, 2],
                'symbol': 'C_2'
            },
            {
                'bar': 1,
                'base': 11,
                'class_id': 'C2',
                'class_label': '14C_2',
                'euler_sign': 1,
                'index': 23,
                'inverse': 22,
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,28)))],
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                        Rational(0,1)
                    ]
                ],
                'order': 4,
                'parity': 1,
                'su2_turn': [3, 2],
                'symbol': 'bar C_2'
            },
            {
                'bar': 0,
                'base': 12,
                'class_id': 'C2',
                'class_label': '14C_2',
                'euler_sign': -1,
                'index': 24,
                'inverse': 25,
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))],
                    [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': 1,
                'su2_turn': [1, 2],
                'symbol': 'C_2'
            },
            {
                'bar': 1,
                'base': 12,
                'class_id': 'C2',
                'class_label': '14C_2',
                'euler_sign': 1,
                'index': 25,
                'inverse': 24,
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))],
                    [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': 1,
                'su2_turn': [3, 2],
                'symbol': 'bar C_2'
            },
            {
                'bar': 0,
                'base': 13,
                'class_id': 'C2',
                'class_label': '14C_2',
                'euler_sign': -1,
                'index': 26,
                'inverse': 27,
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                    [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': 1,
                'su2_turn': [1, 2],
                'symbol': 'C_2'
            },
            {
                'bar': 1,
                'base': 13,
                'class_id': 'C2',
                'class_label': '14C_2',
                'euler_sign': 1,
                'index': 27,
                'inverse': 26,
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                    [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': 1,
                'su2_turn': [3, 2],
                'symbol': 'bar C_2'
            },
            {
                'bar': 0,
                'base': 14,
                'class_id': 'sh',
                'class_label': '2sigma_h',
                'euler_sign': 1,
                'index': 28,
                'inverse': 29,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [1, 2],
                'symbol': 'sigma_h'
            },
            {
                'bar': 1,
                'base': 14,
                'class_id': 'sh',
                'class_label': '2sigma_h',
                'euler_sign': -1,
                'index': 29,
                'inverse': 28,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [3, 2],
                'symbol': 'bar sigma_h'
            },
            {
                'bar': 0,
                'base': 15,
                'class_id': 'S7',
                'class_label': '2S_7',
                'euler_sign': 1,
                'index': 30,
                'inverse': 32,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))]
                ],
                'order': 28,
                'parity': -1,
                'su2_turn': [23, 14],
                'symbol': 'S_7'
            },
            {
                'bar': 1,
                'base': 15,
                'class_id': 'bS7',
                'class_label': 'bar 2S_7',
                'euler_sign': -1,
                'index': 31,
                'inverse': 33,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))]
                ],
                'order': 28,
                'parity': -1,
                'su2_turn': [9, 14],
                'symbol': 'bar S_7'
            },
            {
                'bar': 0,
                'base': 16,
                'class_id': 'S7',
                'class_label': '2S_7',
                'euler_sign': 1,
                'index': 32,
                'inverse': 30,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))]
                ],
                'order': 28,
                'parity': -1,
                'su2_turn': [5, 14],
                'symbol': 'S_7^13'
            },
            {
                'bar': 1,
                'base': 16,
                'class_id': 'bS7',
                'class_label': 'bar 2S_7',
                'euler_sign': -1,
                'index': 33,
                'inverse': 31,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))]
                ],
                'order': 28,
                'parity': -1,
                'su2_turn': [19, 14],
                'symbol': 'bar S_7^13'
            },
            {
                'bar': 0,
                'base': 17,
                'class_id': 'S75',
                'class_label': '2S_7^5',
                'euler_sign': 1,
                'index': 34,
                'inverse': 36,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))]
                ],
                'order': 28,
                'parity': -1,
                'su2_turn': [25, 14],
                'symbol': 'S_7^9'
            },
            {
                'bar': 1,
                'base': 17,
                'class_id': 'bS75',
                'class_label': 'bar 2S_7^5',
                'euler_sign': -1,
                'index': 35,
                'inverse': 37,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))]
                ],
                'order': 28,
                'parity': -1,
                'su2_turn': [11, 14],
                'symbol': 'bar S_7^9'
            },
            {
                'bar': 0,
                'base': 18,
                'class_id': 'S75',
                'class_label': '2S_7^5',
                'euler_sign': 1,
                'index': 36,
                'inverse': 34,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))]
                ],
                'order': 28,
                'parity': -1,
                'su2_turn': [3, 14],
                'symbol': 'S_7^5'
            },
            {
                'bar': 1,
                'base': 18,
                'class_id': 'bS75',
                'class_label': 'bar 2S_7^5',
                'euler_sign': -1,
                'index': 37,
                'inverse': 35,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))]
                ],
                'order': 28,
                'parity': -1,
                'su2_turn': [17, 14],
                'symbol': 'bar S_7^5'
            },
            {
                'bar': 0,
                'base': 19,
                'class_id': 'S73',
                'class_label': '2S_7^3',
                'euler_sign': 1,
                'index': 38,
                'inverse': 40,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28)))
                    ]
                ],
                'order': 28,
                'parity': -1,
                'su2_turn': [27, 14],
                'symbol': 'S_7^3'
            },
            {
                'bar': 1,
                'base': 19,
                'class_id': 'bS73',
                'class_label': 'bar 2S_7^3',
                'euler_sign': -1,
                'index': 39,
                'inverse': 41,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28)))
                    ]
                ],
                'order': 28,
                'parity': -1,
                'su2_turn': [13, 14],
                'symbol': 'bar S_7^3'
            },
            {
                'bar': 0,
                'base': 20,
                'class_id': 'S73',
                'class_label': '2S_7^3',
                'euler_sign': 1,
                'index': 40,
                'inverse': 38,
                'matrix': [
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,28)))]
                ],
                'order': 28,
                'parity': -1,
                'su2_turn': [1, 14],
                'symbol': 'S_7^11'
            },
            {
                'bar': 1,
                'base': 20,
                'class_id': 'bS73',
                'class_label': 'bar 2S_7^3',
                'euler_sign': -1,
                'index': 41,
                'inverse': 39,
                'matrix': [
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,28)))]
                ],
                'order': 28,
                'parity': -1,
                'su2_turn': [15, 14],
                'symbol': 'bar S_7^11'
            },
            {
                'bar': 0,
                'base': 21,
                'class_id': 'sv',
                'class_label': '14sigma_v',
                'euler_sign': 1,
                'index': 42,
                'inverse': 43,
                'matrix': [[Rational(0,1), Rational(1,1)], [Rational(-1,1), Rational(0,1)]],
                'order': 4,
                'parity': -1,
                'su2_turn': [1, 2],
                'symbol': 'sigma_v'
            },
            {
                'bar': 1,
                'base': 21,
                'class_id': 'sv',
                'class_label': '14sigma_v',
                'euler_sign': -1,
                'index': 43,
                'inverse': 42,
                'matrix': [[Rational(0,1), Rational(-1,1)], [Rational(1,1), Rational(0,1)]],
                'order': 4,
                'parity': -1,
                'su2_turn': [3, 2],
                'symbol': 'bar sigma_v'
            },
            {
                'bar': 0,
                'base': 22,
                'class_id': 'sv',
                'class_label': '14sigma_v',
                'euler_sign': -1,
                'index': 44,
                'inverse': 45,
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,7)))],
                    [(Rational(-1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [1, 2],
                'symbol': 'sigma_v'
            },
            {
                'bar': 1,
                'base': 22,
                'class_id': 'sv',
                'class_label': '14sigma_v',
                'euler_sign': 1,
                'index': 45,
                'inverse': 44,
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(4,7)))],
                    [(Rational(1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [3, 2],
                'symbol': 'bar sigma_v'
            },
            {
                'bar': 0,
                'base': 23,
                'class_id': 'sv',
                'class_label': '14sigma_v',
                'euler_sign': -1,
                'index': 46,
                'inverse': 47,
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,7)))],
                    [
                        (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                        Rational(0,1)
                    ]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [1, 2],
                'symbol': 'sigma_v'
            },
            {
                'bar': 1,
                'base': 23,
                'class_id': 'sv',
                'class_label': '14sigma_v',
                'euler_sign': 1,
                'index': 47,
                'inverse': 46,
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,7)))],
                    [
                        (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                        Rational(0,1)
                    ]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [3, 2],
                'symbol': 'bar sigma_v'
            },
            {
                'bar': 0,
                'base': 24,
                'class_id': 'sv',
                'class_label': '14sigma_v',
                'euler_sign': -1,
                'index': 48,
                'inverse': 49,
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,7)))],
                    [(Rational(-1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [1, 2],
                'symbol': 'sigma_v'
            },
            {
                'bar': 1,
                'base': 24,
                'class_id': 'sv',
                'class_label': '14sigma_v',
                'euler_sign': 1,
                'index': 49,
                'inverse': 48,
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,7)))],
                    [(Rational(1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [3, 2],
                'symbol': 'bar sigma_v'
            },
            {
                'bar': 0,
                'base': 25,
                'class_id': 'sv',
                'class_label': '14sigma_v',
                'euler_sign': 1,
                'index': 50,
                'inverse': 51,
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(2,7)))],
                    [(Rational(1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [1, 2],
                'symbol': 'sigma_v'
            },
            {
                'bar': 1,
                'base': 25,
                'class_id': 'sv',
                'class_label': '14sigma_v',
                'euler_sign': -1,
                'index': 51,
                'inverse': 50,
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,7)))],
                    [(Rational(-1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [3, 2],
                'symbol': 'bar sigma_v'
            },
            {
                'bar': 0,
                'base': 26,
                'class_id': 'sv',
                'class_label': '14sigma_v',
                'euler_sign': 1,
                'index': 52,
                'inverse': 53,
                'matrix': [
                    [
                        Rational(0,1),
                        (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                    ],
                    [(Rational(-1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [1, 2],
                'symbol': 'sigma_v'
            },
            {
                'bar': 1,
                'base': 26,
                'class_id': 'sv',
                'class_label': '14sigma_v',
                'euler_sign': -1,
                'index': 53,
                'inverse': 52,
                'matrix': [
                    [
                        Rational(0,1),
                        (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                    ],
                    [(Rational(1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [3, 2],
                'symbol': 'bar sigma_v'
            },
            {
                'bar': 0,
                'base': 27,
                'class_id': 'sv',
                'class_label': '14sigma_v',
                'euler_sign': 1,
                'index': 54,
                'inverse': 55,
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,7)))],
                    [(Rational(1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [1, 2],
                'symbol': 'sigma_v'
            },
            {
                'bar': 1,
                'base': 27,
                'class_id': 'sv',
                'class_label': '14sigma_v',
                'euler_sign': -1,
                'index': 55,
                'inverse': 54,
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,7)))],
                    [(Rational(-1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [3, 2],
                'symbol': 'bar sigma_v'
            }
        ],
        'multiplication_table': [
            [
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
                55
            ],
            [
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
                54
            ],
            [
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
                13,
                12,
                8,
                9,
                26,
                27,
                14,
                15,
                16,
                17,
                18,
                19,
                21,
                20,
                22,
                23,
                24,
                25,
                31,
                30,
                34,
                35,
                28,
                29,
                38,
                39,
                32,
                33,
                40,
                41,
                36,
                37,
                54,
                55,
                43,
                42,
                44,
                45,
                46,
                47,
                48,
                49,
                50,
                51,
                52,
                53
            ],
            [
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
                12,
                13,
                9,
                8,
                27,
                26,
                15,
                14,
                17,
                16,
                19,
                18,
                20,
                21,
                23,
                22,
                25,
                24,
                30,
                31,
                35,
                34,
                29,
                28,
                39,
                38,
                33,
                32,
                41,
                40,
                37,
                36,
                55,
                54,
                42,
                43,
                45,
                44,
                47,
                46,
                49,
                48,
                51,
                50,
                53,
                52
            ],
            [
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
                11,
                10,
                16,
                17,
                18,
                19,
                20,
                21,
                23,
                22,
                24,
                25,
                26,
                27,
                14,
                15,
                32,
                33,
                29,
                28,
                36,
                37,
                30,
                31,
                40,
                41,
                34,
                35,
                38,
                39,
                45,
                44,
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
                42,
                43
            ],
            [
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
                10,
                11,
                17,
                16,
                19,
                18,
                21,
                20,
                22,
                23,
                25,
                24,
                27,
                26,
                15,
                14,
                33,
                32,
                28,
                29,
                37,
                36,
                31,
                30,
                41,
                40,
                35,
                34,
                39,
                38,
                44,
                45,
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
                43,
                42
            ],
            [
                6,
                7,
                10,
                11,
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
                24,
                25,
                26,
                27,
                14,
                15,
                16,
                17,
                19,
                18,
                21,
                20,
                22,
                23,
                35,
                34,
                38,
                39,
                31,
                30,
                40,
                41,
                28,
                29,
                36,
                37,
                32,
                33,
                52,
                53,
                55,
                54,
                43,
                42,
                44,
                45,
                46,
                47,
                48,
                49,
                50,
                51
            ],
            [
                7,
                6,
                11,
                10,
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
                25,
                24,
                27,
                26,
                15,
                14,
                17,
                16,
                18,
                19,
                20,
                21,
                23,
                22,
                34,
                35,
                39,
                38,
                30,
                31,
                41,
                40,
                29,
                28,
                37,
                36,
                33,
                32,
                53,
                52,
                54,
                55,
                42,
                43,
                45,
                44,
                47,
                46,
                49,
                48,
                51,
                50
            ],
            [
                8,
                9,
                4,
                5,
                12,
                13,
                0,
                1,
                11,
                10,
                2,
                3,
                7,
                6,
                18,
                19,
                20,
                21,
                23,
                22,
                25,
                24,
                26,
                27,
                14,
                15,
                16,
                17,
                36,
                37,
                33,
                32,
                40,
                41,
                29,
                28,
                38,
                39,
                30,
                31,
                34,
                35,
                47,
                46,
                48,
                49,
                50,
                51,
                52,
                53,
                54,
                55,
                42,
                43,
                45,
                44
            ],
            [
                9,
                8,
                5,
                4,
                13,
                12,
                1,
                0,
                10,
                11,
                3,
                2,
                6,
                7,
                19,
                18,
                21,
                20,
                22,
                23,
                24,
                25,
                27,
                26,
                15,
                14,
                17,
                16,
                37,
                36,
                32,
                33,
                41,
                40,
                28,
                29,
                39,
                38,
                31,
                30,
                35,
                34,
                46,
                47,
                49,
                48,
                51,
                50,
                53,
                52,
                55,
                54,
                43,
                42,
                44,
                45
            ],
            [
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
                22,
                23,
                24,
                25,
                26,
                27,
                14,
                15,
                17,
                16,
                19,
                18,
                21,
                20,
                39,
                38,
                40,
                41,
                35,
                34,
                36,
                37,
                31,
                30,
                32,
                33,
                28,
                29,
                50,
                51,
                53,
                52,
                55,
                54,
                43,
                42,
                44,
                45,
                46,
                47,
                48,
                49
            ],
            [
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
                23,
                22,
                25,
                24,
                27,
                26,
                15,
                14,
                16,
                17,
                18,
                19,
                20,
                21,
                38,
                39,
                41,
                40,
                34,
                35,
                37,
                36,
                30,
                31,
                33,
                32,
                29,
                28,
                51,
                50,
                52,
                53,
                54,
                55,
                42,
                43,
                45,
                44,
                47,
                46,
                49,
                48
            ],
            [
                12,
                13,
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
                20,
                21,
                23,
                22,
                25,
                24,
                27,
                26,
                14,
                15,
                16,
                17,
                18,
                19,
                40,
                41,
                37,
                36,
                38,
                39,
                33,
                32,
                34,
                35,
                29,
                28,
                30,
                31,
                49,
                48,
                50,
                51,
                52,
                53,
                54,
                55,
                42,
                43,
                45,
                44,
                47,
                46
            ],
            [
                13,
                12,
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
                21,
                20,
                22,
                23,
                24,
                25,
                26,
                27,
                15,
                14,
                17,
                16,
                19,
                18,
                41,
                40,
                36,
                37,
                39,
                38,
                32,
                33,
                35,
                34,
                28,
                29,
                31,
                30,
                48,
                49,
                51,
                50,
                53,
                52,
                55,
                54,
                43,
                42,
                44,
                45,
                46,
                47
            ],
            [
                14,
                15,
                16,
                17,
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
                1,
                0,
                3,
                2,
                7,
                6,
                11,
                10,
                13,
                12,
                9,
                8,
                5,
                4,
                42,
                43,
                44,
                45,
                54,
                55,
                46,
                47,
                52,
                53,
                48,
                49,
                50,
                51,
                29,
                28,
                31,
                30,
                35,
                34,
                39,
                38,
                41,
                40,
                37,
                36,
                33,
                32
            ],
            [
                15,
                14,
                17,
                16,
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
                0,
                1,
                2,
                3,
                6,
                7,
                10,
                11,
                12,
                13,
                8,
                9,
                4,
                5,
                43,
                42,
                45,
                44,
                55,
                54,
                47,
                46,
                53,
                52,
                49,
                48,
                51,
                50,
                28,
                29,
                30,
                31,
                34,
                35,
                38,
                39,
                40,
                41,
                36,
                37,
                32,
                33
            ],
            [
                16,
                17,
                18,
                19,
                14,
                15,
                20,
                21,
                26,
                27,
                23,
                22,
                24,
                25,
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
                13,
                12,
                9,
                8,
                45,
                44,
                46,
                47,
                42,
                43,
                48,
                49,
                54,
                55,
                50,
                51,
                52,
                53,
                33,
                32,
                28,
                29,
                31,
                30,
                35,
                34,
                39,
                38,
                41,
                40,
                37,
                36
            ],
            [
                17,
                16,
                19,
                18,
                15,
                14,
                21,
                20,
                27,
                26,
                22,
                23,
                25,
                24,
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
                12,
                13,
                8,
                9,
                44,
                45,
                47,
                46,
                43,
                42,
                49,
                48,
                55,
                54,
                51,
                50,
                53,
                52,
                32,
                33,
                29,
                28,
                30,
                31,
                34,
                35,
                38,
                39,
                40,
                41,
                36,
                37
            ],
            [
                18,
                19,
                20,
                21,
                16,
                17,
                23,
                22,
                14,
                15,
                25,
                24,
                26,
                27,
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
                13,
                12,
                47,
                46,
                48,
                49,
                45,
                44,
                50,
                51,
                42,
                43,
                52,
                53,
                54,
                55,
                37,
                36,
                32,
                33,
                28,
                29,
                31,
                30,
                35,
                34,
                39,
                38,
                41,
                40
            ],
            [
                19,
                18,
                21,
                20,
                17,
                16,
                22,
                23,
                15,
                14,
                24,
                25,
                27,
                26,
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
                12,
                13,
                46,
                47,
                49,
                48,
                44,
                45,
                51,
                50,
                43,
                42,
                53,
                52,
                55,
                54,
                36,
                37,
                33,
                32,
                29,
                28,
                30,
                31,
                34,
                35,
                38,
                39,
                40,
                41
            ],
            [
                20,
                21,
                23,
                22,
                18,
                19,
                25,
                24,
                16,
                17,
                27,
                26,
                14,
                15,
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
                49,
                48,
                50,
                51,
                47,
                46,
                52,
                53,
                45,
                44,
                54,
                55,
                42,
                43,
                41,
                40,
                36,
                37,
                32,
                33,
                28,
                29,
                31,
                30,
                35,
                34,
                39,
                38
            ],
            [
                21,
                20,
                22,
                23,
                19,
                18,
                24,
                25,
                17,
                16,
                26,
                27,
                15,
                14,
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
                48,
                49,
                51,
                50,
                46,
                47,
                53,
                52,
                44,
                45,
                55,
                54,
                43,
                42,
                40,
                41,
                37,
                36,
                33,
                32,
                29,
                28,
                30,
                31,
                34,
                35,
                38,
                39
            ],
            [
                22,
                23,
                24,
                25,
                21,
                20,
                26,
                27,
                19,
                18,
                14,
                15,
                17,
                16,
                11,
                10,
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
                50,
                51,
                53,
                52,
                48,
                49,
                55,
                54,
                46,
                47,
                43,
                42,
                44,
                45,
                38,
                39,
                41,
                40,
                37,
                36,
                33,
                32,
                29,
                28,
                30,
                31,
                34,
                35
            ],
            [
                23,
                22,
                25,
                24,
                20,
                21,
                27,
                26,
                18,
                19,
                15,
                14,
                16,
                17,
                10,
                11,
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
                51,
                50,
                52,
                53,
                49,
                48,
                54,
                55,
                47,
                46,
                42,
                43,
                45,
                44,
                39,
                38,
                40,
                41,
                36,
                37,
                32,
                33,
                28,
                29,
                31,
                30,
                35,
                34
            ],
            [
                24,
                25,
                26,
                27,
                22,
                23,
                14,
                15,
                21,
                20,
                16,
                17,
                19,
                18,
                7,
                6,
                11,
                10,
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
                52,
                53,
                55,
                54,
                50,
                51,
                43,
                42,
                48,
                49,
                44,
                45,
                46,
                47,
                34,
                35,
                39,
                38,
                41,
                40,
                37,
                36,
                33,
                32,
                29,
                28,
                30,
                31
            ],
            [
                25,
                24,
                27,
                26,
                23,
                22,
                15,
                14,
                20,
                21,
                17,
                16,
                18,
                19,
                6,
                7,
                10,
                11,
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
                53,
                52,
                54,
                55,
                51,
                50,
                42,
                43,
                49,
                48,
                45,
                44,
                47,
                46,
                35,
                34,
                38,
                39,
                40,
                41,
                36,
                37,
                32,
                33,
                28,
                29,
                31,
                30
            ],
            [
                26,
                27,
                14,
                15,
                24,
                25,
                16,
                17,
                22,
                23,
                18,
                19,
                21,
                20,
                3,
                2,
                7,
                6,
                11,
                10,
                12,
                13,
                9,
                8,
                5,
                4,
                1,
                0,
                54,
                55,
                43,
                42,
                52,
                53,
                44,
                45,
                50,
                51,
                46,
                47,
                48,
                49,
                30,
                31,
                35,
                34,
                39,
                38,
                41,
                40,
                37,
                36,
                33,
                32,
                29,
                28
            ],
            [
                27,
                26,
                15,
                14,
                25,
                24,
                17,
                16,
                23,
                22,
                19,
                18,
                20,
                21,
                2,
                3,
                6,
                7,
                10,
                11,
                13,
                12,
                8,
                9,
                4,
                5,
                0,
                1,
                55,
                54,
                42,
                43,
                53,
                52,
                45,
                44,
                51,
                50,
                47,
                46,
                49,
                48,
                31,
                30,
                34,
                35,
                38,
                39,
                40,
                41,
                36,
                37,
                32,
                33,
                28,
                29
            ],
            [
                28,
                29,
                31,
                30,
                32,
                33,
                35,
                34,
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
                46,
                47,
                48,
                49,
                51,
                50,
                53,
                52,
                55,
                54,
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
                19,
                18,
                21,
                20,
                22,
                23,
                24,
                25,
                26,
                27
            ],
            [
                29,
                28,
                30,
                31,
                33,
                32,
                34,
                35,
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
                47,
                46,
                49,
                48,
                50,
                51,
                52,
                53,
                54,
                55,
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
                18,
                19,
                20,
                21,
                23,
                22,
                25,
                24,
                27,
                26
            ],
            [
                30,
                31,
                34,
                35,
                29,
                28,
                38,
                39,
                33,
                32,
                40,
                41,
                37,
                36,
                54,
                55,
                42,
                43,
                45,
                44,
                47,
                46,
                48,
                49,
                50,
                51,
                52,
                53,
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
                12,
                13,
                8,
                9,
                27,
                26,
                14,
                15,
                16,
                17,
                18,
                19,
                20,
                21,
                23,
                22,
                25,
                24
            ],
            [
                31,
                30,
                35,
                34,
                28,
                29,
                39,
                38,
                32,
                33,
                41,
                40,
                36,
                37,
                55,
                54,
                43,
                42,
                44,
                45,
                46,
                47,
                49,
                48,
                51,
                50,
                53,
                52,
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
                13,
                12,
                9,
                8,
                26,
                27,
                15,
                14,
                17,
                16,
                19,
                18,
                21,
                20,
                22,
                23,
                24,
                25
            ],
            [
                32,
                33,
                28,
                29,
                36,
                37,
                31,
                30,
                40,
                41,
                35,
                34,
                38,
                39,
                44,
                45,
                46,
                47,
                48,
                49,
                50,
                51,
                53,
                52,
                55,
                54,
                43,
                42,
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
                10,
                11,
                16,
                17,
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
                14,
                15
            ],
            [
                33,
                32,
                29,
                28,
                37,
                36,
                30,
                31,
                41,
                40,
                34,
                35,
                39,
                38,
                45,
                44,
                47,
                46,
                49,
                48,
                51,
                50,
                52,
                53,
                54,
                55,
                42,
                43,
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
                11,
                10,
                17,
                16,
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
                15,
                14
            ],
            [
                34,
                35,
                38,
                39,
                30,
                31,
                40,
                41,
                29,
                28,
                36,
                37,
                33,
                32,
                52,
                53,
                54,
                55,
                42,
                43,
                45,
                44,
                46,
                47,
                48,
                49,
                50,
                51,
                6,
                7,
                11,
                10,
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
                25,
                24,
                26,
                27,
                14,
                15,
                16,
                17,
                18,
                19,
                20,
                21,
                23,
                22
            ],
            [
                35,
                34,
                39,
                38,
                31,
                30,
                41,
                40,
                28,
                29,
                37,
                36,
                32,
                33,
                53,
                52,
                55,
                54,
                43,
                42,
                44,
                45,
                47,
                46,
                49,
                48,
                51,
                50,
                7,
                6,
                10,
                11,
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
                24,
                25,
                27,
                26,
                15,
                14,
                17,
                16,
                19,
                18,
                21,
                20,
                22,
                23
            ],
            [
                36,
                37,
                32,
                33,
                40,
                41,
                28,
                29,
                38,
                39,
                31,
                30,
                34,
                35,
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
                43,
                42,
                44,
                45,
                9,
                8,
                4,
                5,
                13,
                12,
                0,
                1,
                10,
                11,
                2,
                3,
                6,
                7,
                18,
                19,
                21,
                20,
                22,
                23,
                24,
                25,
                26,
                27,
                14,
                15,
                16,
                17
            ],
            [
                37,
                36,
                33,
                32,
                41,
                40,
                29,
                28,
                39,
                38,
                30,
                31,
                35,
                34,
                47,
                46,
                49,
                48,
                51,
                50,
                53,
                52,
                54,
                55,
                42,
                43,
                45,
                44,
                8,
                9,
                5,
                4,
                12,
                13,
                1,
                0,
                11,
                10,
                3,
                2,
                7,
                6,
                19,
                18,
                20,
                21,
                23,
                22,
                25,
                24,
                27,
                26,
                15,
                14,
                17,
                16
            ],
            [
                38,
                39,
                40,
                41,
                34,
                35,
                36,
                37,
                30,
                31,
                32,
                33,
                29,
                28,
                50,
                51,
                52,
                53,
                54,
                55,
                42,
                43,
                44,
                45,
                46,
                47,
                48,
                49,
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
                23,
                22,
                24,
                25,
                26,
                27,
                14,
                15,
                16,
                17,
                18,
                19,
                20,
                21
            ],
            [
                39,
                38,
                41,
                40,
                35,
                34,
                37,
                36,
                31,
                30,
                33,
                32,
                28,
                29,
                51,
                50,
                53,
                52,
                55,
                54,
                43,
                42,
                45,
                44,
                47,
                46,
                49,
                48,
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
                22,
                23,
                25,
                24,
                27,
                26,
                15,
                14,
                17,
                16,
                19,
                18,
                21,
                20
            ],
            [
                40,
                41,
                36,
                37,
                38,
                39,
                32,
                33,
                34,
                35,
                28,
                29,
                30,
                31,
                48,
                49,
                50,
                51,
                52,
                53,
                54,
                55,
                43,
                42,
                44,
                45,
                46,
                47,
                13,
                12,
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
                20,
                21,
                22,
                23,
                24,
                25,
                26,
                27,
                14,
                15,
                16,
                17,
                18,
                19
            ],
            [
                41,
                40,
                37,
                36,
                39,
                38,
                33,
                32,
                35,
                34,
                29,
                28,
                31,
                30,
                49,
                48,
                51,
                50,
                53,
                52,
                55,
                54,
                42,
                43,
                45,
                44,
                47,
                46,
                12,
                13,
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
                21,
                20,
                23,
                22,
                25,
                24,
                27,
                26,
                15,
                14,
                17,
                16,
                19,
                18
            ],
            [
                42,
                43,
                45,
                44,
                54,
                55,
                47,
                46,
                52,
                53,
                49,
                48,
                50,
                51,
                28,
                29,
                31,
                30,
                35,
                34,
                39,
                38,
                40,
                41,
                36,
                37,
                32,
                33,
                15,
                14,
                16,
                17,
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
                1,
                0,
                2,
                3,
                6,
                7,
                10,
                11,
                13,
                12,
                9,
                8,
                5,
                4
            ],
            [
                43,
                42,
                44,
                45,
                55,
                54,
                46,
                47,
                53,
                52,
                48,
                49,
                51,
                50,
                29,
                28,
                30,
                31,
                34,
                35,
                38,
                39,
                41,
                40,
                37,
                36,
                33,
                32,
                14,
                15,
                17,
                16,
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
                0,
                1,
                3,
                2,
                7,
                6,
                11,
                10,
                12,
                13,
                8,
                9,
                4,
                5
            ],
            [
                44,
                45,
                46,
                47,
                43,
                42,
                48,
                49,
                55,
                54,
                50,
                51,
                53,
                52,
                33,
                32,
                29,
                28,
                30,
                31,
                34,
                35,
                39,
                38,
                41,
                40,
                37,
                36,
                16,
                17,
                19,
                18,
                14,
                15,
                21,
                20,
                26,
                27,
                22,
                23,
                24,
                25,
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
                12,
                13,
                8,
                9
            ],
            [
                45,
                44,
                47,
                46,
                42,
                43,
                49,
                48,
                54,
                55,
                51,
                50,
                52,
                53,
                32,
                33,
                28,
                29,
                31,
                30,
                35,
                34,
                38,
                39,
                40,
                41,
                36,
                37,
                17,
                16,
                18,
                19,
                15,
                14,
                20,
                21,
                27,
                26,
                23,
                22,
                25,
                24,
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
                13,
                12,
                9,
                8
            ],
            [
                46,
                47,
                48,
                49,
                44,
                45,
                50,
                51,
                43,
                42,
                52,
                53,
                55,
                54,
                37,
                36,
                33,
                32,
                29,
                28,
                30,
                31,
                35,
                34,
                39,
                38,
                41,
                40,
                18,
                19,
                21,
                20,
                16,
                17,
                22,
                23,
                14,
                15,
                24,
                25,
                26,
                27,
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
                12,
                13
            ],
            [
                47,
                46,
                49,
                48,
                45,
                44,
                51,
                50,
                42,
                43,
                53,
                52,
                54,
                55,
                36,
                37,
                32,
                33,
                28,
                29,
                31,
                30,
                34,
                35,
                38,
                39,
                40,
                41,
                19,
                18,
                20,
                21,
                17,
                16,
                23,
                22,
                15,
                14,
                25,
                24,
                27,
                26,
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
                13,
                12
            ],
            [
                48,
                49,
                50,
                51,
                46,
                47,
                52,
                53,
                44,
                45,
                54,
                55,
                43,
                42,
                41,
                40,
                37,
                36,
                33,
                32,
                29,
                28,
                31,
                30,
                35,
                34,
                39,
                38,
                20,
                21,
                22,
                23,
                18,
                19,
                24,
                25,
                16,
                17,
                26,
                27,
                14,
                15,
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
                10
            ],
            [
                49,
                48,
                51,
                50,
                47,
                46,
                53,
                52,
                45,
                44,
                55,
                54,
                42,
                43,
                40,
                41,
                36,
                37,
                32,
                33,
                28,
                29,
                30,
                31,
                34,
                35,
                38,
                39,
                21,
                20,
                23,
                22,
                19,
                18,
                25,
                24,
                17,
                16,
                27,
                26,
                15,
                14,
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
                11
            ],
            [
                50,
                51,
                52,
                53,
                48,
                49,
                54,
                55,
                46,
                47,
                42,
                43,
                44,
                45,
                39,
                38,
                41,
                40,
                37,
                36,
                33,
                32,
                28,
                29,
                31,
                30,
                35,
                34,
                23,
                22,
                24,
                25,
                20,
                21,
                26,
                27,
                18,
                19,
                14,
                15,
                16,
                17,
                11,
                10,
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
            ],
            [
                51,
                50,
                53,
                52,
                49,
                48,
                55,
                54,
                47,
                46,
                43,
                42,
                45,
                44,
                38,
                39,
                40,
                41,
                36,
                37,
                32,
                33,
                29,
                28,
                30,
                31,
                34,
                35,
                22,
                23,
                25,
                24,
                21,
                20,
                27,
                26,
                19,
                18,
                15,
                14,
                17,
                16,
                10,
                11,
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
            ],
            [
                52,
                53,
                54,
                55,
                50,
                51,
                42,
                43,
                48,
                49,
                45,
                44,
                46,
                47,
                35,
                34,
                39,
                38,
                41,
                40,
                37,
                36,
                32,
                33,
                28,
                29,
                31,
                30,
                25,
                24,
                26,
                27,
                23,
                22,
                14,
                15,
                20,
                21,
                16,
                17,
                18,
                19,
                7,
                6,
                10,
                11,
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
            ],
            [
                53,
                52,
                55,
                54,
                51,
                50,
                43,
                42,
                49,
                48,
                44,
                45,
                47,
                46,
                34,
                35,
                38,
                39,
                40,
                41,
                36,
                37,
                33,
                32,
                29,
                28,
                30,
                31,
                24,
                25,
                27,
                26,
                22,
                23,
                15,
                14,
                21,
                20,
                17,
                16,
                19,
                18,
                6,
                7,
                11,
                10,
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
            ],
            [
                54,
                55,
                42,
                43,
                52,
                53,
                45,
                44,
                50,
                51,
                47,
                46,
                48,
                49,
                31,
                30,
                35,
                34,
                39,
                38,
                41,
                40,
                36,
                37,
                32,
                33,
                28,
                29,
                27,
                26,
                14,
                15,
                25,
                24,
                16,
                17,
                23,
                22,
                18,
                19,
                20,
                21,
                3,
                2,
                6,
                7,
                10,
                11,
                13,
                12,
                9,
                8,
                5,
                4,
                1,
                0
            ],
            [
                55,
                54,
                43,
                42,
                53,
                52,
                44,
                45,
                51,
                50,
                46,
                47,
                49,
                48,
                30,
                31,
                34,
                35,
                38,
                39,
                40,
                41,
                37,
                36,
                33,
                32,
                29,
                28,
                26,
                27,
                15,
                14,
                24,
                25,
                17,
                16,
                22,
                23,
                19,
                18,
                21,
                20,
                2,
                3,
                7,
                6,
                11,
                10,
                12,
                13,
                8,
                9,
                4,
                5,
                0,
                1
            ]
        ]
    },
    'fusion': {
        'identity': 'A1p',
        'irreps': [
            'A1p',
            'A2p',
            'E1p',
            'E2p',
            'E3p',
            'A1pp',
            'A2pp',
            'E1pp',
            'E2pp',
            'E3pp',
            'E1h',
            'E3h',
            'E5h',
            'E7h',
            'E9h',
            'E11h',
            'E13h'
        ],
        'kind': 'table',
        'n_irreps': 17,
        'products': [
            {
                'a': 'A1p',
                'b': 'E1h',
                'diagonal': False,
                'display': 'E_1/2',
                'terms': [{'irrep': 'E1h', 'mult': 1}]
            },
            {
                'a': 'A1p',
                'b': 'E3h',
                'diagonal': False,
                'display': 'E_3/2',
                'terms': [{'irrep': 'E3h', 'mult': 1}]
            },
            {
                'a': 'A1p',
                'b': 'E5h',
                'diagonal': False,
                'display': 'E_5/2',
                'terms': [{'irrep': 'E5h', 'mult': 1}]
            },
            {
                'a': 'A1p',
                'b': 'E7h',
                'diagonal': False,
                'display': 'E_7/2',
                'terms': [{'irrep': 'E7h', 'mult': 1}]
            },
            {
                'a': 'A1p',
                'b': 'E9h',
                'diagonal': False,
                'display': 'E_9/2',
                'terms': [{'irrep': 'E9h', 'mult': 1}]
            },
            {
                'a': 'A1p',
                'b': 'E11h',
                'diagonal': False,
                'display': 'E_11/2',
                'terms': [{'irrep': 'E11h', 'mult': 1}]
            },
            {
                'a': 'A1p',
                'b': 'E13h',
                'diagonal': False,
                'display': 'E_13/2',
                'terms': [{'irrep': 'E13h', 'mult': 1}]
            },
            {
                'a': 'A2p',
                'b': 'E1h',
                'diagonal': False,
                'display': 'E_1/2',
                'terms': [{'irrep': 'E1h', 'mult': 1}]
            },
            {
                'a': 'A2p',
                'b': 'E3h',
                'diagonal': False,
                'display': 'E_3/2',
                'terms': [{'irrep': 'E3h', 'mult': 1}]
            },
            {
                'a': 'A2p',
                'b': 'E5h',
                'diagonal': False,
                'display': 'E_5/2',
                'terms': [{'irrep': 'E5h', 'mult': 1}]
            },
            {
                'a': 'A2p',
                'b': 'E7h',
                'diagonal': False,
                'display': 'E_7/2',
                'terms': [{'irrep': 'E7h', 'mult': 1}]
            },
            {
                'a': 'A2p',
                'b': 'E9h',
                'diagonal': False,
                'display': 'E_9/2',
                'terms': [{'irrep': 'E9h', 'mult': 1}]
            },
            {
                'a': 'A2p',
                'b': 'E11h',
                'diagonal': False,
                'display': 'E_11/2',
                'terms': [{'irrep': 'E11h', 'mult': 1}]
            },
            {
                'a': 'A2p',
                'b': 'E13h',
                'diagonal': False,
                'display': 'E_13/2',
                'terms': [{'irrep': 'E13h', 'mult': 1}]
            },
            {
                'a': 'E1p',
                'b': 'E1h',
                'diagonal': False,
                'display': 'E_11/2 + E_13/2',
                'terms': [{'irrep': 'E11h', 'mult': 1}, {'irrep': 'E13h', 'mult': 1}]
            },
            {
                'a': 'E1p',
                'b': 'E3h',
                'diagonal': False,
                'display': 'E_9/2 + E_13/2',
                'terms': [{'irrep': 'E9h', 'mult': 1}, {'irrep': 'E13h', 'mult': 1}]
            },
            {
                'a': 'E1p',
                'b': 'E5h',
                'diagonal': False,
                'display': 'E_7/2 + E_11/2',
                'terms': [{'irrep': 'E7h', 'mult': 1}, {'irrep': 'E11h', 'mult': 1}]
            },
            {
                'a': 'E1p',
                'b': 'E7h',
                'diagonal': False,
                'display': 'E_5/2 + E_9/2',
                'terms': [{'irrep': 'E5h', 'mult': 1}, {'irrep': 'E9h', 'mult': 1}]
            },
            {
                'a': 'E1p',
                'b': 'E9h',
                'diagonal': False,
                'display': 'E_3/2 + E_7/2',
                'terms': [{'irrep': 'E3h', 'mult': 1}, {'irrep': 'E7h', 'mult': 1}]
            },
            {
                'a': 'E1p',
                'b': 'E11h',
                'diagonal': False,
                'display': 'E_1/2 + E_5/2',
                'terms': [{'irrep': 'E1h', 'mult': 1}, {'irrep': 'E5h', 'mult': 1}]
            },
            {
                'a': 'E1p',
                'b': 'E13h',
                'diagonal': False,
                'display': 'E_1/2 + E_3/2',
                'terms': [{'irrep': 'E1h', 'mult': 1}, {'irrep': 'E3h', 'mult': 1}]
            },
            {
                'a': 'E2p',
                'b': 'E1h',
                'diagonal': False,
                'display': 'E_3/2 + E_5/2',
                'terms': [{'irrep': 'E3h', 'mult': 1}, {'irrep': 'E5h', 'mult': 1}]
            },
            {
                'a': 'E2p',
                'b': 'E3h',
                'diagonal': False,
                'display': 'E_1/2 + E_7/2',
                'terms': [{'irrep': 'E1h', 'mult': 1}, {'irrep': 'E7h', 'mult': 1}]
            },
            {
                'a': 'E2p',
                'b': 'E5h',
                'diagonal': False,
                'display': 'E_1/2 + E_9/2',
                'terms': [{'irrep': 'E1h', 'mult': 1}, {'irrep': 'E9h', 'mult': 1}]
            },
            {
                'a': 'E2p',
                'b': 'E7h',
                'diagonal': False,
                'display': 'E_3/2 + E_11/2',
                'terms': [{'irrep': 'E3h', 'mult': 1}, {'irrep': 'E11h', 'mult': 1}]
            },
            {
                'a': 'E2p',
                'b': 'E9h',
                'diagonal': False,
                'display': 'E_5/2 + E_13/2',
                'terms': [{'irrep': 'E5h', 'mult': 1}, {'irrep': 'E13h', 'mult': 1}]
            },
            {
                'a': 'E2p',
                'b': 'E11h',
                'diagonal': False,
                'display': 'E_7/2 + E_13/2',
                'terms': [{'irrep': 'E7h', 'mult': 1}, {'irrep': 'E13h', 'mult': 1}]
            },
            {
                'a': 'E2p',
                'b': 'E13h',
                'diagonal': False,
                'display': 'E_9/2 + E_11/2',
                'terms': [{'irrep': 'E9h', 'mult': 1}, {'irrep': 'E11h', 'mult': 1}]
            },
            {
                'a': 'E3p',
                'b': 'E1h',
                'diagonal': False,
                'display': 'E_7/2 + E_9/2',
                'terms': [{'irrep': 'E7h', 'mult': 1}, {'irrep': 'E9h', 'mult': 1}]
            },
            {
                'a': 'E3p',
                'b': 'E3h',
                'diagonal': False,
                'display': 'E_5/2 + E_11/2',
                'terms': [{'irrep': 'E5h', 'mult': 1}, {'irrep': 'E11h', 'mult': 1}]
            },
            {
                'a': 'E3p',
                'b': 'E5h',
                'diagonal': False,
                'display': 'E_3/2 + E_13/2',
                'terms': [{'irrep': 'E3h', 'mult': 1}, {'irrep': 'E13h', 'mult': 1}]
            },
            {
                'a': 'E3p',
                'b': 'E7h',
                'diagonal': False,
                'display': 'E_1/2 + E_13/2',
                'terms': [{'irrep': 'E1h', 'mult': 1}, {'irrep': 'E13h', 'mult': 1}]
            },
            {
                'a': 'E3p',
                'b': 'E9h',
                'diagonal': False,
                'display': 'E_1/2 + E_11/2',
                'terms': [{'irrep': 'E1h', 'mult': 1}, {'irrep': 'E11h', 'mult': 1}]
            },
            {
                'a': 'E3p',
                'b': 'E11h',
                'diagonal': False,
                'display': 'E_3/2 + E_9/2',
                'terms': [{'irrep': 'E3h', 'mult': 1}, {'irrep': 'E9h', 'mult': 1}]
            },
            {
                'a': 'E3p',
                'b': 'E13h',
                'diagonal': False,
                'display': 'E_5/2 + E_7/2',
                'terms': [{'irrep': 'E5h', 'mult': 1}, {'irrep': 'E7h', 'mult': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E1h',
                'diagonal': False,
                'display': 'E_13/2',
                'terms': [{'irrep': 'E13h', 'mult': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E3h',
                'diagonal': False,
                'display': 'E_11/2',
                'terms': [{'irrep': 'E11h', 'mult': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E5h',
                'diagonal': False,
                'display': 'E_9/2',
                'terms': [{'irrep': 'E9h', 'mult': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E7h',
                'diagonal': False,
                'display': 'E_7/2',
                'terms': [{'irrep': 'E7h', 'mult': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E9h',
                'diagonal': False,
                'display': 'E_5/2',
                'terms': [{'irrep': 'E5h', 'mult': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E11h',
                'diagonal': False,
                'display': 'E_3/2',
                'terms': [{'irrep': 'E3h', 'mult': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E13h',
                'diagonal': False,
                'display': 'E_1/2',
                'terms': [{'irrep': 'E1h', 'mult': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E1h',
                'diagonal': False,
                'display': 'E_13/2',
                'terms': [{'irrep': 'E13h', 'mult': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E3h',
                'diagonal': False,
                'display': 'E_11/2',
                'terms': [{'irrep': 'E11h', 'mult': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E5h',
                'diagonal': False,
                'display': 'E_9/2',
                'terms': [{'irrep': 'E9h', 'mult': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E7h',
                'diagonal': False,
                'display': 'E_7/2',
                'terms': [{'irrep': 'E7h', 'mult': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E9h',
                'diagonal': False,
                'display': 'E_5/2',
                'terms': [{'irrep': 'E5h', 'mult': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E11h',
                'diagonal': False,
                'display': 'E_3/2',
                'terms': [{'irrep': 'E3h', 'mult': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E13h',
                'diagonal': False,
                'display': 'E_1/2',
                'terms': [{'irrep': 'E1h', 'mult': 1}]
            },
            {
                'a': 'E1pp',
                'b': 'E1h',
                'diagonal': False,
                'display': 'E_1/2 + E_3/2',
                'terms': [{'irrep': 'E1h', 'mult': 1}, {'irrep': 'E3h', 'mult': 1}]
            },
            {
                'a': 'E1pp',
                'b': 'E3h',
                'diagonal': False,
                'display': 'E_1/2 + E_5/2',
                'terms': [{'irrep': 'E1h', 'mult': 1}, {'irrep': 'E5h', 'mult': 1}]
            },
            {
                'a': 'E1pp',
                'b': 'E5h',
                'diagonal': False,
                'display': 'E_3/2 + E_7/2',
                'terms': [{'irrep': 'E3h', 'mult': 1}, {'irrep': 'E7h', 'mult': 1}]
            },
            {
                'a': 'E1pp',
                'b': 'E7h',
                'diagonal': False,
                'display': 'E_5/2 + E_9/2',
                'terms': [{'irrep': 'E5h', 'mult': 1}, {'irrep': 'E9h', 'mult': 1}]
            },
            {
                'a': 'E1pp',
                'b': 'E9h',
                'diagonal': False,
                'display': 'E_7/2 + E_11/2',
                'terms': [{'irrep': 'E7h', 'mult': 1}, {'irrep': 'E11h', 'mult': 1}]
            },
            {
                'a': 'E1pp',
                'b': 'E11h',
                'diagonal': False,
                'display': 'E_9/2 + E_13/2',
                'terms': [{'irrep': 'E9h', 'mult': 1}, {'irrep': 'E13h', 'mult': 1}]
            },
            {
                'a': 'E1pp',
                'b': 'E13h',
                'diagonal': False,
                'display': 'E_11/2 + E_13/2',
                'terms': [{'irrep': 'E11h', 'mult': 1}, {'irrep': 'E13h', 'mult': 1}]
            },
            {
                'a': 'E2pp',
                'b': 'E1h',
                'diagonal': False,
                'display': 'E_9/2 + E_11/2',
                'terms': [{'irrep': 'E9h', 'mult': 1}, {'irrep': 'E11h', 'mult': 1}]
            },
            {
                'a': 'E2pp',
                'b': 'E3h',
                'diagonal': False,
                'display': 'E_7/2 + E_13/2',
                'terms': [{'irrep': 'E7h', 'mult': 1}, {'irrep': 'E13h', 'mult': 1}]
            },
            {
                'a': 'E2pp',
                'b': 'E5h',
                'diagonal': False,
                'display': 'E_5/2 + E_13/2',
                'terms': [{'irrep': 'E5h', 'mult': 1}, {'irrep': 'E13h', 'mult': 1}]
            },
            {
                'a': 'E2pp',
                'b': 'E7h',
                'diagonal': False,
                'display': 'E_3/2 + E_11/2',
                'terms': [{'irrep': 'E3h', 'mult': 1}, {'irrep': 'E11h', 'mult': 1}]
            },
            {
                'a': 'E2pp',
                'b': 'E9h',
                'diagonal': False,
                'display': 'E_1/2 + E_9/2',
                'terms': [{'irrep': 'E1h', 'mult': 1}, {'irrep': 'E9h', 'mult': 1}]
            },
            {
                'a': 'E2pp',
                'b': 'E11h',
                'diagonal': False,
                'display': 'E_1/2 + E_7/2',
                'terms': [{'irrep': 'E1h', 'mult': 1}, {'irrep': 'E7h', 'mult': 1}]
            },
            {
                'a': 'E2pp',
                'b': 'E13h',
                'diagonal': False,
                'display': 'E_3/2 + E_5/2',
                'terms': [{'irrep': 'E3h', 'mult': 1}, {'irrep': 'E5h', 'mult': 1}]
            },
            {
                'a': 'E3pp',
                'b': 'E1h',
                'diagonal': False,
                'display': 'E_5/2 + E_7/2',
                'terms': [{'irrep': 'E5h', 'mult': 1}, {'irrep': 'E7h', 'mult': 1}]
            },
            {
                'a': 'E3pp',
                'b': 'E3h',
                'diagonal': False,
                'display': 'E_3/2 + E_9/2',
                'terms': [{'irrep': 'E3h', 'mult': 1}, {'irrep': 'E9h', 'mult': 1}]
            },
            {
                'a': 'E3pp',
                'b': 'E5h',
                'diagonal': False,
                'display': 'E_1/2 + E_11/2',
                'terms': [{'irrep': 'E1h', 'mult': 1}, {'irrep': 'E11h', 'mult': 1}]
            },
            {
                'a': 'E3pp',
                'b': 'E7h',
                'diagonal': False,
                'display': 'E_1/2 + E_13/2',
                'terms': [{'irrep': 'E1h', 'mult': 1}, {'irrep': 'E13h', 'mult': 1}]
            },
            {
                'a': 'E3pp',
                'b': 'E9h',
                'diagonal': False,
                'display': 'E_3/2 + E_13/2',
                'terms': [{'irrep': 'E3h', 'mult': 1}, {'irrep': 'E13h', 'mult': 1}]
            },
            {
                'a': 'E3pp',
                'b': 'E11h',
                'diagonal': False,
                'display': 'E_5/2 + E_11/2',
                'terms': [{'irrep': 'E5h', 'mult': 1}, {'irrep': 'E11h', 'mult': 1}]
            },
            {
                'a': 'E3pp',
                'b': 'E13h',
                'diagonal': False,
                'display': 'E_7/2 + E_9/2',
                'terms': [{'irrep': 'E7h', 'mult': 1}, {'irrep': 'E9h', 'mult': 1}]
            },
            {
                'a': 'E1h',
                'antisymmetric': [{'irrep': 'A1p', 'mult': 1}],
                'b': 'E1h',
                'diagonal': True,
                'display': "{A_1'} + A_2' + E_1''",
                'symmetric': [{'irrep': 'A2p', 'mult': 1}, {'irrep': 'E1pp', 'mult': 1}],
                'terms': [
                    {'irrep': 'A1p', 'mult': 1},
                    {'irrep': 'A2p', 'mult': 1},
                    {'irrep': 'E1pp', 'mult': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E3h',
                'diagonal': False,
                'display': "E_2' + E_1''",
                'terms': [{'irrep': 'E2p', 'mult': 1}, {'irrep': 'E1pp', 'mult': 1}]
            },
            {
                'a': 'E1h',
                'b': 'E5h',
                'diagonal': False,
                'display': "E_2' + E_3''",
                'terms': [{'irrep': 'E2p', 'mult': 1}, {'irrep': 'E3pp', 'mult': 1}]
            },
            {
                'a': 'E1h',
                'b': 'E7h',
                'diagonal': False,
                'display': "E_3' + E_3''",
                'terms': [{'irrep': 'E3p', 'mult': 1}, {'irrep': 'E3pp', 'mult': 1}]
            },
            {
                'a': 'E1h',
                'b': 'E9h',
                'diagonal': False,
                'display': "E_3' + E_2''",
                'terms': [{'irrep': 'E3p', 'mult': 1}, {'irrep': 'E2pp', 'mult': 1}]
            },
            {
                'a': 'E1h',
                'b': 'E11h',
                'diagonal': False,
                'display': "E_1' + E_2''",
                'terms': [{'irrep': 'E1p', 'mult': 1}, {'irrep': 'E2pp', 'mult': 1}]
            },
            {
                'a': 'E1h',
                'b': 'E13h',
                'diagonal': False,
                'display': "E_1' + A_1'' + A_2''",
                'terms': [
                    {'irrep': 'E1p', 'mult': 1},
                    {'irrep': 'A1pp', 'mult': 1},
                    {'irrep': 'A2pp', 'mult': 1}
                ]
            },
            {
                'a': 'E3h',
                'antisymmetric': [{'irrep': 'A1p', 'mult': 1}],
                'b': 'E3h',
                'diagonal': True,
                'display': "{A_1'} + A_2' + E_3''",
                'symmetric': [{'irrep': 'A2p', 'mult': 1}, {'irrep': 'E3pp', 'mult': 1}],
                'terms': [
                    {'irrep': 'A1p', 'mult': 1},
                    {'irrep': 'A2p', 'mult': 1},
                    {'irrep': 'E3pp', 'mult': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E5h',
                'diagonal': False,
                'display': "E_3' + E_1''",
                'terms': [{'irrep': 'E3p', 'mult': 1}, {'irrep': 'E1pp', 'mult': 1}]
            },
            {
                'a': 'E3h',
                'b': 'E7h',
                'diagonal': False,
                'display': "E_2' + E_2''",
                'terms': [{'irrep': 'E2p', 'mult': 1}, {'irrep': 'E2pp', 'mult': 1}]
            },
            {
                'a': 'E3h',
                'b': 'E9h',
                'diagonal': False,
                'display': "E_1' + E_3''",
                'terms': [{'irrep': 'E1p', 'mult': 1}, {'irrep': 'E3pp', 'mult': 1}]
            },
            {
                'a': 'E3h',
                'b': 'E11h',
                'diagonal': False,
                'display': "E_3' + A_1'' + A_2''",
                'terms': [
                    {'irrep': 'E3p', 'mult': 1},
                    {'irrep': 'A1pp', 'mult': 1},
                    {'irrep': 'A2pp', 'mult': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E13h',
                'diagonal': False,
                'display': "E_1' + E_2''",
                'terms': [{'irrep': 'E1p', 'mult': 1}, {'irrep': 'E2pp', 'mult': 1}]
            },
            {
                'a': 'E5h',
                'antisymmetric': [{'irrep': 'A1p', 'mult': 1}],
                'b': 'E5h',
                'diagonal': True,
                'display': "{A_1'} + A_2' + E_2''",
                'symmetric': [{'irrep': 'A2p', 'mult': 1}, {'irrep': 'E2pp', 'mult': 1}],
                'terms': [
                    {'irrep': 'A1p', 'mult': 1},
                    {'irrep': 'A2p', 'mult': 1},
                    {'irrep': 'E2pp', 'mult': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E7h',
                'diagonal': False,
                'display': "E_1' + E_1''",
                'terms': [{'irrep': 'E1p', 'mult': 1}, {'irrep': 'E1pp', 'mult': 1}]
            },
            {
                'a': 'E5h',
                'b': 'E9h',
                'diagonal': False,
                'display': "E_2' + A_1'' + A_2''",
                'terms': [
                    {'irrep': 'E2p', 'mult': 1},
                    {'irrep': 'A1pp', 'mult': 1},
                    {'irrep': 'A2pp', 'mult': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E11h',
                'diagonal': False,
                'display': "E_1' + E_3''",
                'terms': [{'irrep': 'E1p', 'mult': 1}, {'irrep': 'E3pp', 'mult': 1}]
            },
            {
                'a': 'E5h',
                'b': 'E13h',
                'diagonal': False,
                'display': "E_3' + E_2''",
                'terms': [{'irrep': 'E3p', 'mult': 1}, {'irrep': 'E2pp', 'mult': 1}]
            },
            {
                'a': 'E7h',
                'antisymmetric': [{'irrep': 'A1p', 'mult': 1}],
                'b': 'E7h',
                'diagonal': True,
                'display': "{A_1'} + A_2' + A_1'' + A_2''",
                'symmetric': [
                    {'irrep': 'A2p', 'mult': 1},
                    {'irrep': 'A1pp', 'mult': 1},
                    {'irrep': 'A2pp', 'mult': 1}
                ],
                'terms': [
                    {'irrep': 'A1p', 'mult': 1},
                    {'irrep': 'A2p', 'mult': 1},
                    {'irrep': 'A1pp', 'mult': 1},
                    {'irrep': 'A2pp', 'mult': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E9h',
                'diagonal': False,
                'display': "E_1' + E_1''",
                'terms': [{'irrep': 'E1p', 'mult': 1}, {'irrep': 'E1pp', 'mult': 1}]
            },
            {
                'a': 'E7h',
                'b': 'E11h',
                'diagonal': False,
                'display': "E_2' + E_2''",
                'terms': [{'irrep': 'E2p', 'mult': 1}, {'irrep': 'E2pp', 'mult': 1}]
            },
            {
                'a': 'E7h',
                'b': 'E13h',
                'diagonal': False,
                'display': "E_3' + E_3''",
                'terms': [{'irrep': 'E3p', 'mult': 1}, {'irrep': 'E3pp', 'mult': 1}]
            },
            {
                'a': 'E9h',
                'antisymmetric': [{'irrep': 'A1p', 'mult': 1}],
                'b': 'E9h',
                'diagonal': True,
                'display': "{A_1'} + A_2' + E_2''",
                'symmetric': [{'irrep': 'A2p', 'mult': 1}, {'irrep': 'E2pp', 'mult': 1}],
                'terms': [
                    {'irrep': 'A1p', 'mult': 1},
                    {'irrep': 'A2p', 'mult': 1},
                    {'irrep': 'E2pp', 'mult': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E11h',
                'diagonal': False,
                'display': "E_3' + E_1''",
                'terms': [{'irrep': 'E3p', 'mult': 1}, {'irrep': 'E1pp', 'mult': 1}]
            },
            {
                'a': 'E9h',
                'b': 'E13h',
                'diagonal': False,
                'display': "E_2' + E_3''",
                'terms': [{'irrep': 'E2p', 'mult': 1}, {'irrep': 'E3pp', 'mult': 1}]
            },
            {
                'a': 'E11h',
                'antisymmetric': [{'irrep': 'A1p', 'mult': 1}],
                'b': 'E11h',
                'diagonal': True,
                'display': "{A_1'} + A_2' + E_3''",
                'symmetric': [{'irrep': 'A2p', 'mult': 1}, {'irrep': 'E3pp', 'mult': 1}],
                'terms': [
                    {'irrep': 'A1p', 'mult': 1},
                    {'irrep': 'A2p', 'mult': 1},
                    {'irrep': 'E3pp', 'mult': 1}
                ]
            },
            {
                'a': 'E11h',
                'b': 'E13h',
                'diagonal': False,
                'display': "E_2' + E_1''",
                'terms': [{'irrep': 'E2p', 'mult': 1}, {'irrep': 'E1pp', 'mult': 1}]
            },
            {
                'a': 'E13h',
                'antisymmetric': [{'irrep': 'A1p', 'mult': 1}],
                'b': 'E13h',
                'diagonal': True,
                'display': "{A_1'} + A_2' + E_1''",
                'symmetric': [{'irrep': 'A2p', 'mult': 1}, {'irrep': 'E1pp', 'mult': 1}],
                'terms': [
                    {'irrep': 'A1p', 'mult': 1},
                    {'irrep': 'A2p', 'mult': 1},
                    {'irrep': 'E1pp', 'mult': 1}
                ]
            }
        ],
        'vector_products': 'rotation/D7h#/fusion/products'
    },
    'group': {
        'abstract_type': 'Z_7 : Q_8',
        'alternative_names': [],
        'altmann_T': 36,
        'automorphisms': {
            'class_orbits': [
                ['E'],
                ['bE'],
                ['C7', 'bC72', 'C73'],
                ['bC7', 'C72', 'bC73'],
                ['C2', 'sv'],
                ['sh'],
                ['S7', 'bS7', 'S75', 'bS75', 'S73', 'bS73']
            ],
            'induced_class_orbits': [
                ['E'],
                ['bE'],
                ['C7'],
                ['bC7'],
                ['C72'],
                ['bC72'],
                ['C73'],
                ['bC73'],
                ['C2'],
                ['sh'],
                ['S7'],
                ['bS7'],
                ['S75'],
                ['bS75'],
                ['S73'],
                ['bS73'],
                ['sv']
            ],
            'induced_irrep_orbits': [
                ['A1p'],
                ['A2p'],
                ['E1p'],
                ['E2p'],
                ['E3p'],
                ['A1pp'],
                ['A2pp'],
                ['E1pp'],
                ['E2pp'],
                ['E3pp'],
                ['E1h'],
                ['E3h'],
                ['E5h'],
                ['E7h'],
                ['E9h'],
                ['E11h'],
                ['E13h']
            ],
            'induced_order': 28,
            'inner_order': 28,
            'irrep_orbits': [
                ['A1p'],
                ['A2p'],
                ['E1p', 'E2p', 'E3p'],
                ['A1pp', 'A2pp'],
                ['E1pp', 'E2pp', 'E3pp'],
                ['E1h', 'E3h', 'E5h', 'E9h', 'E11h', 'E13h'],
                ['E7h']
            ],
            'order': 336,
            'outer_order': 12
        },
        'center': {'double_class': '2C1', 'index': 28, 'node': 'n01', 'order': 2, 'symbol': '2C_1'},
        'centralizer': {'normalizer_index': 28, 'symbol': '2C_i'},
        'commutator_subgroup': {'double_class': '2C7', 'index': 4, 'node': 'n07', 'order': 14, 'symbol': '2C_7'},
        'conway_smith': {'reason': 'not-in-source', 'value': None},
        'cover_of': 'rotation/D7h#',
        'gap_smallgroup_id': [56, 3],
        'hermann_mauguin': '^d-14m2',
        'hk': {'H': '2D_14', 'K': '2D_7'},
        'normalizer': {'index': 2, 'symbol': '2D_14h'},
        'order': 56,
        'product_form': {
            'count': {'direct': 0, 'semidirect': 1},
            'decomposable': True,
            'direct': [],
            'semidirect': [
                {
                    'H': {
                        'class_ids': ['C72', 'E', 'bC7', 'bC73'],
                        'class_size': 1,
                        'double_class': 'C7',
                        'node': 'n05',
                        'order': 7,
                        'symbol': 'C_7'
                    },
                    'K': {
                        'class_ids': ['C2', 'E', 'bE', 'sh', 'sv'],
                        'class_size': 7,
                        'double_class': '2C2v',
                        'node': 'n06',
                        'order': 8,
                        'symbol': '2C_2v'
                    },
                    'symbol': 'C_7 : 2C_2v'
                }
            ],
            'su2_subgroup': {
                'double_class': '2D7',
                'improper_complements': [],
                'index': 2,
                'node': 'n08',
                'symbol': '2D_7'
            }
        },
        'schur_multiplier': {'invariants': [], 'order': 1},
        'su2_subgroup': '2D_7',
        'symbol': '2D_7h',
        'symmetry_number': 'rotation/D7h#/group/symmetry_number'
    },
    'harmonics': 'rotation/D7h#/fundamental_domain/harmonics',
    'invariants': {
        'binary': {
            'generators': [
                {'degree': 4, 'poly': {'2': Rational(1,1)}},
                {'degree': 28, 'poly': {'0': Rational(1,1), '28': Rational(1,1)}},
                {'degree': 30, 'poly': {'1': Rational(1,1), '29': Rational(-1,1)}}
            ],
            'hilbert_series': {
                'denominator': [4, 28],
                'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
            },
            'image_order': 56,
            'relation': {
                'degree': 60,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(1,1)},
                    {'exponents': [1, 2, 0], 'value': Rational(-1,1)},
                    {'exponents': [15, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'semi_invariants': [
                {
                    'generators': [
                        {'degree': 2, 'poly': {'1': Rational(1,1)}},
                        {'degree': 28, 'poly': {'0': Rational(1,1), '28': Rational(-1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [4, 28],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "A_2'",
                    'irrep_id': 'A2p'
                },
                {
                    'generators': [
                        {'degree': 14, 'poly': {'0': Rational(1,1), '14': Rational(-1,1)}},
                        {'degree': 16, 'poly': {'1': Rational(1,1), '15': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [4, 28],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]
                    },
                    'irrep': "A_1''",
                    'irrep_id': 'A1pp'
                },
                {
                    'generators': [
                        {'degree': 14, 'poly': {'0': Rational(1,1), '14': Rational(1,1)}},
                        {'degree': 16, 'poly': {'1': Rational(1,1), '15': Rational(-1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [4, 28],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]
                    },
                    'irrep': "A_2''",
                    'irrep_id': 'A2pp'
                }
            ],
            'type': 'D_16'
        },
        'molien': {
            'irreps': [
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [4, 28],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': 'E_1/2',
                    'irrep_id': 'E1h'
                },
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [4, 28],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': 'E_3/2',
                    'irrep_id': 'E3h'
                },
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [4, 28],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': 'E_5/2',
                    'irrep_id': 'E5h'
                },
                {
                    'dim': 2,
                    'hilbert_series': {'denominator': [4, 4], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'irrep': 'E_7/2',
                    'irrep_id': 'E7h'
                },
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [4, 28],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': 'E_9/2',
                    'irrep_id': 'E9h'
                },
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [4, 28],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': 'E_11/2',
                    'irrep_id': 'E11h'
                },
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [4, 28],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': 'E_13/2',
                    'irrep_id': 'E13h'
                }
            ],
            'levels': []
        },
        'vector_pairs': 'rotation/D7h#/invariants/vector_pairs'
    },
    'jj_configurations': {
        'levels': [
            {
                'dim': 2,
                'kind': 'pseudoreal',
                'members': ['E1h'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'E1h', 'multiplicity': 1}]},
                    {'n': 2, 'terms': [{'irrep': 'A1p', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'pseudoreal',
                'members': ['E3h'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'E3h', 'multiplicity': 1}]},
                    {'n': 2, 'terms': [{'irrep': 'A1p', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'pseudoreal',
                'members': ['E5h'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'E5h', 'multiplicity': 1}]},
                    {'n': 2, 'terms': [{'irrep': 'A1p', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'pseudoreal',
                'members': ['E7h'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'E7h', 'multiplicity': 1}]},
                    {'n': 2, 'terms': [{'irrep': 'A1p', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'pseudoreal',
                'members': ['E9h'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'E9h', 'multiplicity': 1}]},
                    {'n': 2, 'terms': [{'irrep': 'A1p', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'pseudoreal',
                'members': ['E11h'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'E11h', 'multiplicity': 1}]},
                    {'n': 2, 'terms': [{'irrep': 'A1p', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'pseudoreal',
                'members': ['E13h'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'E13h', 'multiplicity': 1}]},
                    {'n': 2, 'terms': [{'irrep': 'A1p', 'multiplicity': 1}]}
                ]
            }
        ],
        'rule': 'Lambda^n of the spinor level L, n = 0, ..., dim L: chi = e_n(g), n e_n = sum_{k=1}^{n} (-1)^(k-1) e_(n-k) chi_L(g^k); Lambda^(d-n)(L) = Lambda^n(L) (x) Lambda^d(L)'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D7h.json.gz',
        'levels': [
            {
                'dimension': 2,
                'level': 'E1h',
                'operators': {
                    'terms': [
                        {'irrep': 'A1p', 'multiplicity': 1},
                        {'irrep': 'A2p', 'multiplicity': 1},
                        {'irrep': 'E1pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'axial': [1], 'polar': [2]}
                },
                'rows': {'axial': {'count': [0, 2, 0, 2, 0]}, 'polar': {'count': [1, 0, 2, 0, 2]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 2, 0, 0, 0, 0, 1, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 1, 0, 0, 0, 0, 2]}
                }
            },
            {
                'dimension': 2,
                'level': 'E3h',
                'operators': {
                    'terms': [
                        {'irrep': 'A1p', 'multiplicity': 1},
                        {'irrep': 'A2p', 'multiplicity': 1},
                        {'irrep': 'E3pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'axial': [1]}
                },
                'rows': {'axial': {'count': [0, 1, 0, 2, 1]}, 'polar': {'count': [1, 0, 1, 0, 2]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 1, 0, 1, 1, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 0, 0, 1, 1, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'level': 'E5h',
                'operators': {
                    'terms': [
                        {'irrep': 'A1p', 'multiplicity': 1},
                        {'irrep': 'A2p', 'multiplicity': 1},
                        {'irrep': 'E2pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'axial': [1, 2]}
                },
                'rows': {'axial': {'count': [0, 1, 1, 1, 1]}, 'polar': {'count': [1, 0, 1, 1, 1]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 1, 1, 0, 0, 1, 0, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 0, 1, 0, 0, 1, 1]}
                }
            },
            {
                'dimension': 2,
                'level': 'E7h',
                'operators': {
                    'terms': [
                        {'irrep': 'A1p', 'multiplicity': 1},
                        {'irrep': 'A2p', 'multiplicity': 1},
                        {'irrep': 'A1pp', 'multiplicity': 1},
                        {'irrep': 'A2pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': 0,
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'axial': [0, 1, 2], 'polar': [1]}
                },
                'rows': {'axial': {'count': [1, 1, 1, 1, 1]}, 'polar': {'count': [1, 1, 1, 1, 1]}},
                'series': {
                    'axial': {'denominator': [1, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [1, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'level': 'E9h',
                'operators': {
                    'terms': [
                        {'irrep': 'A1p', 'multiplicity': 1},
                        {'irrep': 'A2p', 'multiplicity': 1},
                        {'irrep': 'E2pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'axial': [1, 2]}
                },
                'rows': {'axial': {'count': [0, 1, 1, 1, 1]}, 'polar': {'count': [1, 0, 1, 1, 1]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 1, 1, 0, 0, 1, 0, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 0, 1, 0, 0, 1, 1]}
                }
            },
            {
                'dimension': 2,
                'level': 'E11h',
                'operators': {
                    'terms': [
                        {'irrep': 'A1p', 'multiplicity': 1},
                        {'irrep': 'A2p', 'multiplicity': 1},
                        {'irrep': 'E3pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'axial': [1]}
                },
                'rows': {'axial': {'count': [0, 1, 0, 2, 1]}, 'polar': {'count': [1, 0, 1, 0, 2]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 1, 0, 1, 1, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 0, 0, 1, 1, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'level': 'E13h',
                'operators': {
                    'terms': [
                        {'irrep': 'A1p', 'multiplicity': 1},
                        {'irrep': 'A2p', 'multiplicity': 1},
                        {'irrep': 'E1pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'axial': [1], 'polar': [2]}
                },
                'rows': {'axial': {'count': [0, 2, 0, 2, 0]}, 'polar': {'count': [1, 0, 2, 0, 2]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 2, 0, 0, 0, 0, 1, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 1, 0, 0, 0, 0, 2]}
                }
            },
            {
                'dimension': 2,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1p', 'multiplicity': 1},
                        {'irrep': 'A2p', 'multiplicity': 1},
                        {'irrep': 'E1pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'axial': [1], 'polar': [2]}
                },
                'rows': {'axial': {'count': [0, 2, 0, 2, 0]}, 'polar': {'count': [1, 0, 2, 0, 2]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 2, 0, 0, 0, 0, 1, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 1, 0, 0, 0, 0, 2]}
                }
            },
            {
                'dimension': 4,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1p', 'multiplicity': 2},
                        {'irrep': 'A2p', 'multiplicity': 2},
                        {'irrep': 'E2p', 'multiplicity': 2},
                        {'irrep': 'E1pp', 'multiplicity': 3},
                        {'irrep': 'E3pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 0,
                    'g_matrix_rank': 3,
                    'operator_span': 8,
                    'splits_first_order': {'axial': [1], 'polar': [0, 2]}
                },
                'rows': {'axial': {'count': [0, 5, 0, 8, 1]}, 'polar': {'count': [2, 0, 7, 0, 8]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 5, 0, 3, 1, 0, 5, 0, 2]},
                    'polar': {'denominator': [2, 7], 'numerator': [2, 0, 5, 0, 1, 3, 0, 5]}
                }
            }
        ]
    },
    'orbifold': 'rotation/D7h#/orbifold',
    'schema': 'point-group-atlas/double/group/1',
    'spin_orbit_levels': {
        'levels': [
            {
                'orbital': "A_1'",
                'orbital_id': 'A1p',
                'terms': [{'irrep': 'E_1/2', 'irrep_id': 'E1h', 'multiplicity': 1}],
                'twoS': 1
            },
            {
                'orbital': "A_1'",
                'orbital_id': 'A1p',
                'terms': [
                    {'irrep': "A_2'", 'irrep_id': 'A2p', 'multiplicity': 1},
                    {'irrep': "E_1''", 'irrep_id': 'E1pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "A_1'",
                'orbital_id': 'A1p',
                'terms': [
                    {'irrep': 'E_1/2', 'irrep_id': 'E1h', 'multiplicity': 1},
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "A_1'",
                'orbital_id': 'A1p',
                'terms': [
                    {'irrep': "A_1'", 'irrep_id': 'A1p', 'multiplicity': 1},
                    {'irrep': "E_2'", 'irrep_id': 'E2p', 'multiplicity': 1},
                    {'irrep': "E_1''", 'irrep_id': 'E1pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "A_1'",
                'orbital_id': 'A1p',
                'terms': [
                    {'irrep': 'E_1/2', 'irrep_id': 'E1h', 'multiplicity': 1},
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 1},
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "A_1'",
                'orbital_id': 'A1p',
                'terms': [
                    {'irrep': "A_2'", 'irrep_id': 'A2p', 'multiplicity': 1},
                    {'irrep': "E_2'", 'irrep_id': 'E2p', 'multiplicity': 1},
                    {'irrep': "E_1''", 'irrep_id': 'E1pp', 'multiplicity': 1},
                    {'irrep': "E_3''", 'irrep_id': 'E3pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "A_1'",
                'orbital_id': 'A1p',
                'terms': [
                    {'irrep': 'E_1/2', 'irrep_id': 'E1h', 'multiplicity': 1},
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 1},
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1},
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "A_2'",
                'orbital_id': 'A2p',
                'terms': [{'irrep': 'E_1/2', 'irrep_id': 'E1h', 'multiplicity': 1}],
                'twoS': 1
            },
            {
                'orbital': "A_2'",
                'orbital_id': 'A2p',
                'terms': [
                    {'irrep': "A_1'", 'irrep_id': 'A1p', 'multiplicity': 1},
                    {'irrep': "E_1''", 'irrep_id': 'E1pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "A_2'",
                'orbital_id': 'A2p',
                'terms': [
                    {'irrep': 'E_1/2', 'irrep_id': 'E1h', 'multiplicity': 1},
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "A_2'",
                'orbital_id': 'A2p',
                'terms': [
                    {'irrep': "A_2'", 'irrep_id': 'A2p', 'multiplicity': 1},
                    {'irrep': "E_2'", 'irrep_id': 'E2p', 'multiplicity': 1},
                    {'irrep': "E_1''", 'irrep_id': 'E1pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "A_2'",
                'orbital_id': 'A2p',
                'terms': [
                    {'irrep': 'E_1/2', 'irrep_id': 'E1h', 'multiplicity': 1},
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 1},
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "A_2'",
                'orbital_id': 'A2p',
                'terms': [
                    {'irrep': "A_1'", 'irrep_id': 'A1p', 'multiplicity': 1},
                    {'irrep': "E_2'", 'irrep_id': 'E2p', 'multiplicity': 1},
                    {'irrep': "E_1''", 'irrep_id': 'E1pp', 'multiplicity': 1},
                    {'irrep': "E_3''", 'irrep_id': 'E3pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "A_2'",
                'orbital_id': 'A2p',
                'terms': [
                    {'irrep': 'E_1/2', 'irrep_id': 'E1h', 'multiplicity': 1},
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 1},
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1},
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "E_1'",
                'orbital_id': 'E1p',
                'terms': [
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 1},
                    {'irrep': 'E_13/2', 'irrep_id': 'E13h', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "E_1'",
                'orbital_id': 'E1p',
                'terms': [
                    {'irrep': "E_1'", 'irrep_id': 'E1p', 'multiplicity': 1},
                    {'irrep': "A_1''", 'irrep_id': 'A1pp', 'multiplicity': 1},
                    {'irrep': "A_2''", 'irrep_id': 'A2pp', 'multiplicity': 1},
                    {'irrep': "E_2''", 'irrep_id': 'E2pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "E_1'",
                'orbital_id': 'E1p',
                'terms': [
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1},
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 1},
                    {'irrep': 'E_13/2', 'irrep_id': 'E13h', 'multiplicity': 2}
                ],
                'twoS': 3
            },
            {
                'orbital': "E_1'",
                'orbital_id': 'E1p',
                'terms': [
                    {'irrep': "E_1'", 'irrep_id': 'E1p', 'multiplicity': 2},
                    {'irrep': "E_3'", 'irrep_id': 'E3p', 'multiplicity': 1},
                    {'irrep': "A_1''", 'irrep_id': 'A1pp', 'multiplicity': 1},
                    {'irrep': "A_2''", 'irrep_id': 'A2pp', 'multiplicity': 1},
                    {'irrep': "E_2''", 'irrep_id': 'E2pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "E_1'",
                'orbital_id': 'E1p',
                'terms': [
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1},
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1},
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 2},
                    {'irrep': 'E_13/2', 'irrep_id': 'E13h', 'multiplicity': 2}
                ],
                'twoS': 5
            },
            {
                'orbital': "E_1'",
                'orbital_id': 'E1p',
                'terms': [
                    {'irrep': "E_1'", 'irrep_id': 'E1p', 'multiplicity': 2},
                    {'irrep': "E_3'", 'irrep_id': 'E3p', 'multiplicity': 1},
                    {'irrep': "A_1''", 'irrep_id': 'A1pp', 'multiplicity': 1},
                    {'irrep': "A_2''", 'irrep_id': 'A2pp', 'multiplicity': 1},
                    {'irrep': "E_2''", 'irrep_id': 'E2pp', 'multiplicity': 2},
                    {'irrep': "E_3''", 'irrep_id': 'E3pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "E_1'",
                'orbital_id': 'E1p',
                'terms': [
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1},
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1},
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 2},
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 2},
                    {'irrep': 'E_13/2', 'irrep_id': 'E13h', 'multiplicity': 2}
                ],
                'twoS': 7
            },
            {
                'orbital': "E_2'",
                'orbital_id': 'E2p',
                'terms': [
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 1},
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "E_2'",
                'orbital_id': 'E2p',
                'terms': [
                    {'irrep': "E_2'", 'irrep_id': 'E2p', 'multiplicity': 1},
                    {'irrep': "E_1''", 'irrep_id': 'E1pp', 'multiplicity': 1},
                    {'irrep': "E_3''", 'irrep_id': 'E3pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "E_2'",
                'orbital_id': 'E2p',
                'terms': [
                    {'irrep': 'E_1/2', 'irrep_id': 'E1h', 'multiplicity': 1},
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 1},
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1},
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "E_2'",
                'orbital_id': 'E2p',
                'terms': [
                    {'irrep': "A_1'", 'irrep_id': 'A1p', 'multiplicity': 1},
                    {'irrep': "A_2'", 'irrep_id': 'A2p', 'multiplicity': 1},
                    {'irrep': "E_2'", 'irrep_id': 'E2p', 'multiplicity': 1},
                    {'irrep': "E_3'", 'irrep_id': 'E3p', 'multiplicity': 1},
                    {'irrep': "E_1''", 'irrep_id': 'E1pp', 'multiplicity': 1},
                    {'irrep': "E_3''", 'irrep_id': 'E3pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "E_2'",
                'orbital_id': 'E2p',
                'terms': [
                    {'irrep': 'E_1/2', 'irrep_id': 'E1h', 'multiplicity': 2},
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 1},
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1},
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1},
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "E_2'",
                'orbital_id': 'E2p',
                'terms': [
                    {'irrep': "A_1'", 'irrep_id': 'A1p', 'multiplicity': 1},
                    {'irrep': "A_2'", 'irrep_id': 'A2p', 'multiplicity': 1},
                    {'irrep': "E_2'", 'irrep_id': 'E2p', 'multiplicity': 1},
                    {'irrep': "E_3'", 'irrep_id': 'E3p', 'multiplicity': 1},
                    {'irrep': "E_1''", 'irrep_id': 'E1pp', 'multiplicity': 2},
                    {'irrep': "E_2''", 'irrep_id': 'E2pp', 'multiplicity': 1},
                    {'irrep': "E_3''", 'irrep_id': 'E3pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "E_2'",
                'orbital_id': 'E2p',
                'terms': [
                    {'irrep': 'E_1/2', 'irrep_id': 'E1h', 'multiplicity': 2},
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 2},
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1},
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1},
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1},
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "E_3'",
                'orbital_id': 'E3p',
                'terms': [
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1},
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "E_3'",
                'orbital_id': 'E3p',
                'terms': [
                    {'irrep': "E_3'", 'irrep_id': 'E3p', 'multiplicity': 1},
                    {'irrep': "E_2''", 'irrep_id': 'E2pp', 'multiplicity': 1},
                    {'irrep': "E_3''", 'irrep_id': 'E3pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "E_3'",
                'orbital_id': 'E3p',
                'terms': [
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1},
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1},
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1},
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "E_3'",
                'orbital_id': 'E3p',
                'terms': [
                    {'irrep': "E_1'", 'irrep_id': 'E1p', 'multiplicity': 1},
                    {'irrep': "E_2'", 'irrep_id': 'E2p', 'multiplicity': 1},
                    {'irrep': "E_3'", 'irrep_id': 'E3p', 'multiplicity': 1},
                    {'irrep': "E_2''", 'irrep_id': 'E2pp', 'multiplicity': 1},
                    {'irrep': "E_3''", 'irrep_id': 'E3pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "E_3'",
                'orbital_id': 'E3p',
                'terms': [
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 1},
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1},
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1},
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1},
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 1},
                    {'irrep': 'E_13/2', 'irrep_id': 'E13h', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "E_3'",
                'orbital_id': 'E3p',
                'terms': [
                    {'irrep': "E_1'", 'irrep_id': 'E1p', 'multiplicity': 1},
                    {'irrep': "E_2'", 'irrep_id': 'E2p', 'multiplicity': 1},
                    {'irrep': "E_3'", 'irrep_id': 'E3p', 'multiplicity': 1},
                    {'irrep': "A_1''", 'irrep_id': 'A1pp', 'multiplicity': 1},
                    {'irrep': "A_2''", 'irrep_id': 'A2pp', 'multiplicity': 1},
                    {'irrep': "E_1''", 'irrep_id': 'E1pp', 'multiplicity': 1},
                    {'irrep': "E_2''", 'irrep_id': 'E2pp', 'multiplicity': 1},
                    {'irrep': "E_3''", 'irrep_id': 'E3pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "E_3'",
                'orbital_id': 'E3p',
                'terms': [
                    {'irrep': 'E_1/2', 'irrep_id': 'E1h', 'multiplicity': 1},
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 1},
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1},
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1},
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1},
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 1},
                    {'irrep': 'E_13/2', 'irrep_id': 'E13h', 'multiplicity': 2}
                ],
                'twoS': 7
            },
            {
                'orbital': "A_1''",
                'orbital_id': 'A1pp',
                'terms': [{'irrep': 'E_13/2', 'irrep_id': 'E13h', 'multiplicity': 1}],
                'twoS': 1
            },
            {
                'orbital': "A_1''",
                'orbital_id': 'A1pp',
                'terms': [
                    {'irrep': "E_1'", 'irrep_id': 'E1p', 'multiplicity': 1},
                    {'irrep': "A_2''", 'irrep_id': 'A2pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "A_1''",
                'orbital_id': 'A1pp',
                'terms': [
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 1},
                    {'irrep': 'E_13/2', 'irrep_id': 'E13h', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "A_1''",
                'orbital_id': 'A1pp',
                'terms': [
                    {'irrep': "E_1'", 'irrep_id': 'E1p', 'multiplicity': 1},
                    {'irrep': "A_1''", 'irrep_id': 'A1pp', 'multiplicity': 1},
                    {'irrep': "E_2''", 'irrep_id': 'E2pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "A_1''",
                'orbital_id': 'A1pp',
                'terms': [
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1},
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 1},
                    {'irrep': 'E_13/2', 'irrep_id': 'E13h', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "A_1''",
                'orbital_id': 'A1pp',
                'terms': [
                    {'irrep': "E_1'", 'irrep_id': 'E1p', 'multiplicity': 1},
                    {'irrep': "E_3'", 'irrep_id': 'E3p', 'multiplicity': 1},
                    {'irrep': "A_2''", 'irrep_id': 'A2pp', 'multiplicity': 1},
                    {'irrep': "E_2''", 'irrep_id': 'E2pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "A_1''",
                'orbital_id': 'A1pp',
                'terms': [
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1},
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1},
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 1},
                    {'irrep': 'E_13/2', 'irrep_id': 'E13h', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "A_2''",
                'orbital_id': 'A2pp',
                'terms': [{'irrep': 'E_13/2', 'irrep_id': 'E13h', 'multiplicity': 1}],
                'twoS': 1
            },
            {
                'orbital': "A_2''",
                'orbital_id': 'A2pp',
                'terms': [
                    {'irrep': "E_1'", 'irrep_id': 'E1p', 'multiplicity': 1},
                    {'irrep': "A_1''", 'irrep_id': 'A1pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "A_2''",
                'orbital_id': 'A2pp',
                'terms': [
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 1},
                    {'irrep': 'E_13/2', 'irrep_id': 'E13h', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "A_2''",
                'orbital_id': 'A2pp',
                'terms': [
                    {'irrep': "E_1'", 'irrep_id': 'E1p', 'multiplicity': 1},
                    {'irrep': "A_2''", 'irrep_id': 'A2pp', 'multiplicity': 1},
                    {'irrep': "E_2''", 'irrep_id': 'E2pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "A_2''",
                'orbital_id': 'A2pp',
                'terms': [
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1},
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 1},
                    {'irrep': 'E_13/2', 'irrep_id': 'E13h', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "A_2''",
                'orbital_id': 'A2pp',
                'terms': [
                    {'irrep': "E_1'", 'irrep_id': 'E1p', 'multiplicity': 1},
                    {'irrep': "E_3'", 'irrep_id': 'E3p', 'multiplicity': 1},
                    {'irrep': "A_1''", 'irrep_id': 'A1pp', 'multiplicity': 1},
                    {'irrep': "E_2''", 'irrep_id': 'E2pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "A_2''",
                'orbital_id': 'A2pp',
                'terms': [
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1},
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1},
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 1},
                    {'irrep': 'E_13/2', 'irrep_id': 'E13h', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "E_1''",
                'orbital_id': 'E1pp',
                'terms': [
                    {'irrep': 'E_1/2', 'irrep_id': 'E1h', 'multiplicity': 1},
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "E_1''",
                'orbital_id': 'E1pp',
                'terms': [
                    {'irrep': "A_1'", 'irrep_id': 'A1p', 'multiplicity': 1},
                    {'irrep': "A_2'", 'irrep_id': 'A2p', 'multiplicity': 1},
                    {'irrep': "E_2'", 'irrep_id': 'E2p', 'multiplicity': 1},
                    {'irrep': "E_1''", 'irrep_id': 'E1pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "E_1''",
                'orbital_id': 'E1pp',
                'terms': [
                    {'irrep': 'E_1/2', 'irrep_id': 'E1h', 'multiplicity': 2},
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 1},
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "E_1''",
                'orbital_id': 'E1pp',
                'terms': [
                    {'irrep': "A_1'", 'irrep_id': 'A1p', 'multiplicity': 1},
                    {'irrep': "A_2'", 'irrep_id': 'A2p', 'multiplicity': 1},
                    {'irrep': "E_2'", 'irrep_id': 'E2p', 'multiplicity': 1},
                    {'irrep': "E_1''", 'irrep_id': 'E1pp', 'multiplicity': 2},
                    {'irrep': "E_3''", 'irrep_id': 'E3pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "E_1''",
                'orbital_id': 'E1pp',
                'terms': [
                    {'irrep': 'E_1/2', 'irrep_id': 'E1h', 'multiplicity': 2},
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 2},
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1},
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "E_1''",
                'orbital_id': 'E1pp',
                'terms': [
                    {'irrep': "A_1'", 'irrep_id': 'A1p', 'multiplicity': 1},
                    {'irrep': "A_2'", 'irrep_id': 'A2p', 'multiplicity': 1},
                    {'irrep': "E_2'", 'irrep_id': 'E2p', 'multiplicity': 2},
                    {'irrep': "E_3'", 'irrep_id': 'E3p', 'multiplicity': 1},
                    {'irrep': "E_1''", 'irrep_id': 'E1pp', 'multiplicity': 2},
                    {'irrep': "E_3''", 'irrep_id': 'E3pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "E_1''",
                'orbital_id': 'E1pp',
                'terms': [
                    {'irrep': 'E_1/2', 'irrep_id': 'E1h', 'multiplicity': 2},
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 2},
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 2},
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1},
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "E_2''",
                'orbital_id': 'E2pp',
                'terms': [
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1},
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "E_2''",
                'orbital_id': 'E2pp',
                'terms': [
                    {'irrep': "E_1'", 'irrep_id': 'E1p', 'multiplicity': 1},
                    {'irrep': "E_3'", 'irrep_id': 'E3p', 'multiplicity': 1},
                    {'irrep': "E_2''", 'irrep_id': 'E2pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "E_2''",
                'orbital_id': 'E2pp',
                'terms': [
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1},
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1},
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 1},
                    {'irrep': 'E_13/2', 'irrep_id': 'E13h', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "E_2''",
                'orbital_id': 'E2pp',
                'terms': [
                    {'irrep': "E_1'", 'irrep_id': 'E1p', 'multiplicity': 1},
                    {'irrep': "E_3'", 'irrep_id': 'E3p', 'multiplicity': 1},
                    {'irrep': "A_1''", 'irrep_id': 'A1pp', 'multiplicity': 1},
                    {'irrep': "A_2''", 'irrep_id': 'A2pp', 'multiplicity': 1},
                    {'irrep': "E_2''", 'irrep_id': 'E2pp', 'multiplicity': 1},
                    {'irrep': "E_3''", 'irrep_id': 'E3pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "E_2''",
                'orbital_id': 'E2pp',
                'terms': [
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1},
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1},
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1},
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 1},
                    {'irrep': 'E_13/2', 'irrep_id': 'E13h', 'multiplicity': 2}
                ],
                'twoS': 5
            },
            {
                'orbital': "E_2''",
                'orbital_id': 'E2pp',
                'terms': [
                    {'irrep': "E_1'", 'irrep_id': 'E1p', 'multiplicity': 2},
                    {'irrep': "E_2'", 'irrep_id': 'E2p', 'multiplicity': 1},
                    {'irrep': "E_3'", 'irrep_id': 'E3p', 'multiplicity': 1},
                    {'irrep': "A_1''", 'irrep_id': 'A1pp', 'multiplicity': 1},
                    {'irrep': "A_2''", 'irrep_id': 'A2pp', 'multiplicity': 1},
                    {'irrep': "E_2''", 'irrep_id': 'E2pp', 'multiplicity': 1},
                    {'irrep': "E_3''", 'irrep_id': 'E3pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "E_2''",
                'orbital_id': 'E2pp',
                'terms': [
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 1},
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1},
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1},
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1},
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 2},
                    {'irrep': 'E_13/2', 'irrep_id': 'E13h', 'multiplicity': 2}
                ],
                'twoS': 7
            },
            {
                'orbital': "E_3''",
                'orbital_id': 'E3pp',
                'terms': [
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1},
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "E_3''",
                'orbital_id': 'E3pp',
                'terms': [
                    {'irrep': "E_2'", 'irrep_id': 'E2p', 'multiplicity': 1},
                    {'irrep': "E_3'", 'irrep_id': 'E3p', 'multiplicity': 1},
                    {'irrep': "E_3''", 'irrep_id': 'E3pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "E_3''",
                'orbital_id': 'E3pp',
                'terms': [
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 1},
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1},
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1},
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "E_3''",
                'orbital_id': 'E3pp',
                'terms': [
                    {'irrep': "E_2'", 'irrep_id': 'E2p', 'multiplicity': 1},
                    {'irrep': "E_3'", 'irrep_id': 'E3p', 'multiplicity': 1},
                    {'irrep': "E_1''", 'irrep_id': 'E1pp', 'multiplicity': 1},
                    {'irrep': "E_2''", 'irrep_id': 'E2pp', 'multiplicity': 1},
                    {'irrep': "E_3''", 'irrep_id': 'E3pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "E_3''",
                'orbital_id': 'E3pp',
                'terms': [
                    {'irrep': 'E_1/2', 'irrep_id': 'E1h', 'multiplicity': 1},
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 1},
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1},
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1},
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1},
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "E_3''",
                'orbital_id': 'E3pp',
                'terms': [
                    {'irrep': "A_1'", 'irrep_id': 'A1p', 'multiplicity': 1},
                    {'irrep': "A_2'", 'irrep_id': 'A2p', 'multiplicity': 1},
                    {'irrep': "E_1'", 'irrep_id': 'E1p', 'multiplicity': 1},
                    {'irrep': "E_2'", 'irrep_id': 'E2p', 'multiplicity': 1},
                    {'irrep': "E_3'", 'irrep_id': 'E3p', 'multiplicity': 1},
                    {'irrep': "E_1''", 'irrep_id': 'E1pp', 'multiplicity': 1},
                    {'irrep': "E_2''", 'irrep_id': 'E2pp', 'multiplicity': 1},
                    {'irrep': "E_3''", 'irrep_id': 'E3pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "E_3''",
                'orbital_id': 'E3pp',
                'terms': [
                    {'irrep': 'E_1/2', 'irrep_id': 'E1h', 'multiplicity': 2},
                    {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'multiplicity': 1},
                    {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'multiplicity': 1},
                    {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'multiplicity': 1},
                    {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'multiplicity': 1},
                    {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'multiplicity': 1},
                    {'irrep': 'E_13/2', 'irrep_id': 'E13h', 'multiplicity': 1}
                ],
                'twoS': 7
            }
        ],
        'twoS_range': [1, 7]
    },
    'spin_orbitals': {
        'form': 'LS',
        'shells': [
            {
                'functions': ['s'],
                'l': 0,
                'levels': [
                    {
                        'blocks': [
                            {
                                'dim': 2,
                                'irrep': 'E_1/2',
                                'irrep_id': 'E1h',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'c': Rational(1,1), 'function': 's', 'twoMs': -1}], 'mu': 1},
                                    {'components': [{'c': Rational(1,1), 'function': 's', 'twoMs': 1}], 'mu': 2}
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "A_1'",
                        'orbital_id': 'A1p'
                    }
                ],
                'shell': 's'
            },
            {
                'functions': ['p_x', 'p_y', 'p_z'],
                'l': 1,
                'levels': [
                    {
                        'blocks': [
                            {
                                'dim': 2,
                                'irrep': 'E_11/2',
                                'irrep_id': 'E11h',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'p_x', 'twoMs': 1},
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'c': Rational(-1,1), 'function': 'p_x', 'twoMs': -1},
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_13/2',
                                'irrep_id': 'E13h',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'p_x', 'twoMs': -1},
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'p_x', 'twoMs': 1},
                                            {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "E_1'",
                        'orbital_id': 'E1p'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 2,
                                'irrep': 'E_13/2',
                                'irrep_id': 'E13h',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'c': Rational(1,1), 'function': 'p_z', 'twoMs': 1}], 'mu': 1},
                                    {'components': [{'c': Rational(-1,1), 'function': 'p_z', 'twoMs': -1}], 'mu': 2}
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "A_2''",
                        'orbital_id': 'A2pp'
                    }
                ],
                'shell': 'p'
            },
            {
                'functions': ['d_z2', 'd_x2-y2', 'd_xy', 'd_yz', 'd_zx'],
                'l': 2,
                'levels': [
                    {
                        'blocks': [
                            {
                                'dim': 2,
                                'irrep': 'E_1/2',
                                'irrep_id': 'E1h',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'c': Rational(1,1), 'function': 'd_z2', 'twoMs': -1}], 'mu': 1},
                                    {'components': [{'c': Rational(1,1), 'function': 'd_z2', 'twoMs': 1}], 'mu': 2}
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "A_1'",
                        'orbital_id': 'A1p'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 2,
                                'irrep': 'E_3/2',
                                'irrep_id': 'E3h',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': 1},
                                            {'c': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'c': Rational(-1,1), 'function': 'd_x2-y2', 'twoMs': -1},
                                            {'c': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_5/2',
                                'irrep_id': 'E5h',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': -1},
                                            {'c': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': 1},
                                            {'c': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "E_2'",
                        'orbital_id': 'E2p'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 2,
                                'irrep': 'E_1/2',
                                'irrep_id': 'E1h',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_yz', 'twoMs': 1},
                                            {'c': Rational(-1,1), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_yz', 'twoMs': -1},
                                            {'c': Rational(1,1), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_3/2',
                                'irrep_id': 'E3h',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_yz', 'twoMs': -1},
                                            {'c': Rational(-1,1), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_yz', 'twoMs': 1},
                                            {'c': Rational(-1,1), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "E_1''",
                        'orbital_id': 'E1pp'
                    }
                ],
                'shell': 'd'
            },
            {
                'functions': ['f_z3', 'f_xz2', 'f_yz2', 'f_z(x2-y2)', 'f_xyz', 'f_x(x2-3y2)', 'f_y(3x2-y2)'],
                'l': 3,
                'levels': [
                    {
                        'blocks': [
                            {
                                'dim': 2,
                                'irrep': 'E_11/2',
                                'irrep_id': 'E11h',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'f_xz2', 'twoMs': 1},
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'c': Rational(-1,1), 'function': 'f_xz2', 'twoMs': -1},
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_13/2',
                                'irrep_id': 'E13h',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'f_xz2', 'twoMs': -1},
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'f_xz2', 'twoMs': 1},
                                            {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "E_1'",
                        'orbital_id': 'E1p'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 2,
                                'irrep': 'E_7/2',
                                'irrep_id': 'E7h',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'f_x(x2-3y2)', 'twoMs': 1},
                                            {
                                                'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'c': Rational(-1,1), 'function': 'f_x(x2-3y2)', 'twoMs': -1},
                                            {
                                                'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_9/2',
                                'irrep_id': 'E9h',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'f_x(x2-3y2)', 'twoMs': -1},
                                            {
                                                'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'f_x(x2-3y2)', 'twoMs': 1},
                                            {
                                                'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "E_3'",
                        'orbital_id': 'E3p'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 2,
                                'irrep': 'E_13/2',
                                'irrep_id': 'E13h',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'c': Rational(1,1), 'function': 'f_z3', 'twoMs': 1}], 'mu': 1},
                                    {'components': [{'c': Rational(-1,1), 'function': 'f_z3', 'twoMs': -1}], 'mu': 2}
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "A_2''",
                        'orbital_id': 'A2pp'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 2,
                                'irrep': 'E_9/2',
                                'irrep_id': 'E9h',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'f_z(x2-y2)', 'twoMs': 1},
                                            {'c': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'c': Rational(-1,1), 'function': 'f_z(x2-y2)', 'twoMs': -1},
                                            {'c': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_11/2',
                                'irrep_id': 'E11h',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'f_z(x2-y2)', 'twoMs': -1},
                                            {'c': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'f_z(x2-y2)', 'twoMs': 1},
                                            {'c': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "E_2''",
                        'orbital_id': 'E2pp'
                    }
                ],
                'shell': 'f'
            }
        ]
    },
    'subduction_basis': {
        'allowed_m': {
            'modulus': 27,
            'residues': [
                {'irrep': 'E_1/2', 'irrep_id': 'E1h', 'residues': [1, 26]},
                {'irrep': 'E_3/2', 'irrep_id': 'E3h', 'residues': [2, 3, 24, 25]},
                {'irrep': 'E_5/2', 'irrep_id': 'E5h', 'residues': [4, 5, 22, 23]},
                {'irrep': 'E_7/2', 'irrep_id': 'E7h', 'residues': [6, 7, 20, 21]},
                {'irrep': 'E_9/2', 'irrep_id': 'E9h', 'residues': [8, 9, 18, 19]},
                {'irrep': 'E_11/2', 'irrep_id': 'E11h', 'residues': [10, 11, 16, 17]},
                {'irrep': 'E_13/2', 'irrep_id': 'E13h', 'residues': [12, 13, 14, 15]}
            ]
        },
        'closed_form': {
            'abelian_index': 2,
            'abelian_part': '2C_Nh',
            'cases': [
                {
                    'case': '2G abelian (there is no flip)',
                    'dim': 1,
                    'kind': 'single_ket',
                    'vectors': "|j,m>; for the second irrep of a complex pair (-1)^(j+m) |j,m>, the image under time reversal of the first irrep's |j,-m>; for a real irrep the copies |j,m>, -(-1)^(j-m) |j,-m> (m > 0), a pair"
                },
                {
                    'case': 'chi_m != chi_-m',
                    'dim': 2,
                    'kind': 'partner_pair',
                    'vectors': 'mu = 1: |j,m_1>; mu = 2: c |j,-m_1>, c = +1 or -1 (the partner law), both times i when c = (-1)^(j-m_1)'
                },
                {
                    'case': 'chi_m = chi_-m, m > 0',
                    'dim': 1,
                    'kind': 'pm_pair',
                    'vectors': '|j,m> + s |j,-m>: s = +1 and s = -1 for the flip (C_2x, 0), s = +i and s = -i for the flip (sigma_v(xz), 0); for the second irrep of a complex pair times conj(s) (-1)^(j-m)'
                }
            ],
            'flip': 'C_2x',
            'multiplicity': [
                {
                    'formula': 'floor(2J/28) + floor((2J+1)/28) + 1',
                    'irrep': 'E_1/2',
                    'irrep_id': 'E1h'
                },
                {
                    'formula': 'floor((2J+3)/28) + floor((2J+25)/28)',
                    'irrep': 'E_3/2',
                    'irrep_id': 'E3h'
                },
                {
                    'formula': 'floor((2J+5)/28) + floor((2J+23)/28)',
                    'irrep': 'E_5/2',
                    'irrep_id': 'E5h'
                },
                {'formula': 'floor((2J+7)/14)', 'irrep': 'E_7/2', 'irrep_id': 'E7h'},
                {
                    'formula': 'floor((2J+9)/28) + floor((2J+19)/28)',
                    'irrep': 'E_9/2',
                    'irrep_id': 'E9h'
                },
                {
                    'formula': 'floor((2J+11)/28) + floor((2J+17)/28)',
                    'irrep': 'E_11/2',
                    'irrep_id': 'E11h'
                },
                {
                    'formula': 'floor((2J+13)/28) + floor((2J+15)/28)',
                    'irrep': 'E_13/2',
                    'irrep_id': 'E13h'
                }
            ],
            'parity_label_map': {
                'E_1/2': 'E_13/2',
                'E_11/2': 'E_3/2',
                'E_13/2': 'E_1/2',
                'E_3/2': 'E_11/2',
                'E_5/2': 'E_9/2',
                'E_7/2': 'E_7/2',
                'E_9/2': 'E_5/2'
            },
            'parity_rule': 'D^(j,-1)|2G = (D^(j,+1)|2G) (x) det: at parity -1 a block keeps its kets and its label is multiplied by det (parity_label_map); inside a 2-dimensional block the partner order, c and the factor i are set again at that parity',
            'structure_theorem': 'A = 2G n 2C_infh acts diagonally on |j,m>; either 2G = A (abelian) or [2G:A] = 2 with the coset generated by one flip (the field flip: the lift (C_2x, 0) or (sigma_v(xz), 0)) sending |j,m> to a multiple of |j,-m>'
        },
        'enumerated': {
            'block_count': 66,
            'blocks': [
                {
                    'dim': 2,
                    'irrep': 'E_1/2',
                    'irrep_id': 'E1h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 1,
                    'twoJ': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2',
                    'irrep_id': 'E1h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 1,
                    'twoJ': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 1}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_3/2',
                    'irrep_id': 'E3h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 3,
                    'twoJ': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2',
                    'irrep_id': 'E1h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 1,
                    'twoJ': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_3/2',
                    'irrep_id': 'E3h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 3,
                    'twoJ': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 3}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_5/2',
                    'irrep_id': 'E5h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 5,
                    'twoJ': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2',
                    'irrep_id': 'E1h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 1,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 1}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_3/2',
                    'irrep_id': 'E3h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 3,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_5/2',
                    'irrep_id': 'E5h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 5,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 5}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_7/2',
                    'irrep_id': 'E7h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 7,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2',
                    'irrep_id': 'E1h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 1,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_3/2',
                    'irrep_id': 'E3h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 3,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 3}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_5/2',
                    'irrep_id': 'E5h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 5,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_7/2',
                    'irrep_id': 'E7h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 7,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 7}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_9/2',
                    'irrep_id': 'E9h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 9,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2',
                    'irrep_id': 'E1h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 1,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 1}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_3/2',
                    'irrep_id': 'E3h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 3,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_5/2',
                    'irrep_id': 'E5h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 5,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 5}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_7/2',
                    'irrep_id': 'E7h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 7,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_9/2',
                    'irrep_id': 'E9h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 9,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 9}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_11/2',
                    'irrep_id': 'E11h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 11,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2',
                    'irrep_id': 'E1h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 1,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_3/2',
                    'irrep_id': 'E3h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 3,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 3}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_5/2',
                    'irrep_id': 'E5h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 5,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_7/2',
                    'irrep_id': 'E7h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 7,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 7}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_9/2',
                    'irrep_id': 'E9h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 9,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_11/2',
                    'irrep_id': 'E11h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 11,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 11}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_13/2',
                    'irrep_id': 'E13h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 13,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2',
                    'irrep_id': 'E1h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 1,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 1}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_3/2',
                    'irrep_id': 'E3h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 3,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_5/2',
                    'irrep_id': 'E5h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 5,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 5}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_7/2',
                    'irrep_id': 'E7h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 7,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_9/2',
                    'irrep_id': 'E9h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 9,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 9}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_11/2',
                    'irrep_id': 'E11h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 11,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_13/2',
                    'irrep_id': 'E13h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 13,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 13}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_13/2',
                    'irrep_id': 'E13h',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 15,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 15}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -15}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2',
                    'irrep_id': 'E1h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 1,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_3/2',
                    'irrep_id': 'E3h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 3,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 3}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_5/2',
                    'irrep_id': 'E5h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 5,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_7/2',
                    'irrep_id': 'E7h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 7,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 7}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_9/2',
                    'irrep_id': 'E9h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 9,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_11/2',
                    'irrep_id': 'E11h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 11,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 11}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_11/2',
                    'irrep_id': 'E11h',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 17,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -17}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_13/2',
                    'irrep_id': 'E13h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 13,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_13/2',
                    'irrep_id': 'E13h',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 15,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 15}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2',
                    'irrep_id': 'E1h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 1,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 1}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_3/2',
                    'irrep_id': 'E3h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 3,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_5/2',
                    'irrep_id': 'E5h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 5,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 5}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_7/2',
                    'irrep_id': 'E7h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 7,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_9/2',
                    'irrep_id': 'E9h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 9,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 9}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_9/2',
                    'irrep_id': 'E9h',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 19,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 19}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -19}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_11/2',
                    'irrep_id': 'E11h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 11,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_11/2',
                    'irrep_id': 'E11h',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 17,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -17}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_13/2',
                    'irrep_id': 'E13h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 13,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 13}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_13/2',
                    'irrep_id': 'E13h',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 15,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 15}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -15}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2',
                    'irrep_id': 'E1h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 1,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_3/2',
                    'irrep_id': 'E3h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 3,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 3}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_5/2',
                    'irrep_id': 'E5h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 5,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_7/2',
                    'irrep_id': 'E7h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 7,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 7}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_7/2',
                    'irrep_id': 'E7h',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 21,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 21}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -21}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_9/2',
                    'irrep_id': 'E9h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 9,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_9/2',
                    'irrep_id': 'E9h',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 19,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 19}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -19}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_11/2',
                    'irrep_id': 'E11h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 11,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 11}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_11/2',
                    'irrep_id': 'E11h',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 17,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -17}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_13/2',
                    'irrep_id': 'E13h',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_twoM': 13,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 2}
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_13/2',
                    'irrep_id': 'E13h',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 15,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 15}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 2}
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'generating_function': {
            'denominator': [2, 28],
            'numerators': [
                {
                    'coefficients': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': 'E_1/2',
                    'irrep_id': 'E1h'
                },
                {
                    'coefficients': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': 'E_3/2',
                    'irrep_id': 'E3h'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': 'E_5/2',
                    'irrep_id': 'E5h'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': 'E_7/2',
                    'irrep_id': 'E7h'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': 'E_9/2',
                    'irrep_id': 'E9h'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
                    'irrep': 'E_11/2',
                    'irrep_id': 'E11h'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
                    'irrep': 'E_13/2',
                    'irrep_id': 'E13h'
                }
            ]
        },
        'integer_J': 'rotation/D7h#/subduction_basis',
        'status': 'closed-form'
    },
    'subduction_embeddings': {
        'alternative_table_count': 1,
        'count': 12,
        'embeddings': [
            {
                'class_size': 1,
                'elements': [0],
                'id': 'n00',
                'monomorphism': {'count': 1, 'determined': True, 'distinct_subductions': 1, 'map': [0], 'setting': []},
                'normal': True,
                'normalizer_order': 56,
                'preimage_node': 'n01',
                'subgroup': {'double_class': 'C1', 'index': 56, 'order': 1, 'symbol': 'C_1'},
                'transversal': [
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
                    55
                ]
            },
            {
                'class_size': 1,
                'elements': [0, 1],
                'id': 'n01',
                'monomorphism': {
                    'count': 1,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'}
                    ]
                },
                'normal': True,
                'normalizer_order': 56,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1h',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1h',
                        'terms': [{'irrep': 'A1h', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1h',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3h',
                        'terms': [{'irrep': 'A1h', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1h',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5h',
                        'terms': [{'irrep': 'A1h', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1h',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E7h',
                        'terms': [{'irrep': 'A1h', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1h',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E9h',
                        'terms': [{'irrep': 'A1h', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1h',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E11h',
                        'terms': [{'irrep': 'A1h', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1h',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E13h',
                        'terms': [{'irrep': 'A1h', 'multiplicity': 2}]
                    }
                ],
                'subgroup': {'double_class': '2C1', 'index': 28, 'order': 2, 'symbol': '2C_1'},
                'transversal': [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54],
                'vector_subduction': 'rotation/D7h#/subduction_embeddings/embeddings/0/subduction'
            },
            {
                'class_size': 7,
                'elements': [0, 1, 14, 15],
                'id': 'n02',
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 14, 15],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {'g_class': 'C2', 'g_index': 14, 'g_symbol': 'C_2', 'h_index': 2, 'h_symbol': 'C_2'}
                    ]
                },
                'normal': False,
                'normalizer_order': 8,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E7h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E9h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E11h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E13h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C2', 'index': 14, 'order': 4, 'symbol': '2C_2'},
                'transversal': [0, 2, 4, 6, 8, 10, 12, 28, 30, 32, 34, 36, 38, 40],
                'vector_subduction': 'rotation/D7h#/subduction_embeddings/embeddings/1/subduction'
            },
            {
                'class_size': 1,
                'elements': [0, 1, 28, 29],
                'id': 'n03',
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 28, 29],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {
                            'g_class': 'sh',
                            'g_index': 28,
                            'g_symbol': 'sigma_h',
                            'h_index': 2,
                            'h_symbol': 'sigma_v'
                        }
                    ]
                },
                'normal': True,
                'normalizer_order': 56,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E7h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E9h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E11h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E13h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C1v', 'index': 14, 'order': 4, 'symbol': '2C_1v'},
                'transversal': [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26],
                'vector_subduction': 'rotation/D7h#/subduction_embeddings/embeddings/2/subduction'
            },
            {
                'class_size': 7,
                'elements': [0, 1, 42, 43],
                'id': 'n04',
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 42, 43],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {
                            'g_class': 'sv',
                            'g_index': 42,
                            'g_symbol': 'sigma_v',
                            'h_index': 2,
                            'h_symbol': 'sigma_v'
                        }
                    ]
                },
                'normal': False,
                'normalizer_order': 8,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E7h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E9h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E11h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E13h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C1v', 'index': 14, 'order': 4, 'symbol': '2C_1v'},
                'transversal': [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26],
                'vector_subduction': 'rotation/D7h#/subduction_embeddings/embeddings/3/subduction'
            },
            {
                'class_size': 1,
                'elements': [0, 3, 5, 6, 8, 11, 13],
                'id': 'n05',
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 3, 6, 11, 13, 8, 5],
                    'setting': [
                        {
                            'g_class': 'bC7',
                            'g_index': 3,
                            'g_symbol': 'bar C_7',
                            'h_index': 1,
                            'h_symbol': 'C_7'
                        }
                    ]
                },
                'normal': True,
                'normalizer_order': 56,
                'preimage_node': 'n07',
                'subgroup': {'double_class': 'C7', 'index': 8, 'order': 7, 'symbol': 'C_7'},
                'transversal': [0, 1, 14, 15, 28, 29, 42, 43]
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 1, 14, 15, 42, 43, 29, 28],
                        'setting': [
                            {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                            {'g_class': 'C2', 'g_index': 14, 'g_symbol': 'C_2', 'h_index': 2, 'h_symbol': 'C_2'},
                            {
                                'g_class': 'sv',
                                'g_index': 42,
                                'g_symbol': 'sigma_v',
                                'h_index': 4,
                                'h_symbol': 'sigma_v'
                            }
                        ],
                        'subduction': [
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'E1h',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E1h',
                                'terms': [{'irrep': 'E1h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'E1h',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E3h',
                                'terms': [{'irrep': 'E1h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'E1h',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E5h',
                                'terms': [{'irrep': 'E1h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'E1h',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E7h',
                                'terms': [{'irrep': 'E1h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'E1h',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E9h',
                                'terms': [{'irrep': 'E1h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'E1h',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E11h',
                                'terms': [{'irrep': 'E1h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'E1h',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E13h',
                                'terms': [{'irrep': 'E1h', 'multiplicity': 1}]
                            }
                        ],
                        'vector_subduction': 'rotation/D7h#/subduction_embeddings/embeddings/4/alternative_settings/0/subduction'
                    }
                ],
                'class_size': 7,
                'elements': [0, 1, 14, 15, 28, 29, 42, 43],
                'id': 'n06',
                'monomorphism': {
                    'count': 8,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 14, 15, 28, 29, 42, 43],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {'g_class': 'C2', 'g_index': 14, 'g_symbol': 'C_2', 'h_index': 2, 'h_symbol': 'C_2'},
                        {
                            'g_class': 'sh',
                            'g_index': 28,
                            'g_symbol': 'sigma_h',
                            'h_index': 4,
                            'h_symbol': 'sigma_v'
                        }
                    ]
                },
                'normal': False,
                'normalizer_order': 8,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': 'E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]},
                                    {
                                        'mu': 2,
                                        'terms': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1h',
                        'terms': [{'irrep': 'E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': 'E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]},
                                    {
                                        'mu': 2,
                                        'terms': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3h',
                        'terms': [{'irrep': 'E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': 'E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]},
                                    {
                                        'mu': 2,
                                        'terms': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5h',
                        'terms': [{'irrep': 'E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': 'E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]},
                                    {
                                        'mu': 2,
                                        'terms': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E7h',
                        'terms': [{'irrep': 'E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': 'E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]},
                                    {
                                        'mu': 2,
                                        'terms': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E9h',
                        'terms': [{'irrep': 'E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': 'E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]},
                                    {
                                        'mu': 2,
                                        'terms': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E11h',
                        'terms': [{'irrep': 'E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': 'E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]},
                                    {
                                        'mu': 2,
                                        'terms': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E13h',
                        'terms': [{'irrep': 'E1h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C2v', 'index': 7, 'order': 8, 'symbol': '2C_2v'},
                'transversal': [0, 2, 4, 6, 8, 10, 12],
                'vector_subduction': 'rotation/D7h#/subduction_embeddings/embeddings/4/subduction'
            },
            {
                'class_size': 1,
                'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
                'id': 'n07',
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 6, 7, 10, 11, 12, 13, 8, 9, 4, 5],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {'g_class': 'C7', 'g_index': 2, 'g_symbol': 'C_7', 'h_index': 2, 'h_symbol': 'C_7'}
                    ]
                },
                'normal': True,
                'normalizer_order': 56,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E3h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E3h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3h',
                        'terms': [{'irrep': '1E3h', 'multiplicity': 1}, {'irrep': '2E3h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E5h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E5h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5h',
                        'terms': [{'irrep': '1E5h', 'multiplicity': 1}, {'irrep': '2E5h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A7h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A7h',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E7h',
                        'terms': [{'irrep': 'A7h', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E5h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E5h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E9h',
                        'terms': [{'irrep': '1E5h', 'multiplicity': 1}, {'irrep': '2E5h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E3h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E3h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E11h',
                        'terms': [{'irrep': '1E3h', 'multiplicity': 1}, {'irrep': '2E3h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E13h',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C7', 'index': 4, 'order': 14, 'symbol': '2C_7'},
                'transversal': [0, 14, 28, 42],
                'vector_subduction': 'rotation/D7h#/subduction_embeddings/embeddings/5/subduction'
            },
            {
                'class_size': 1,
                'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27],
                'id': 'n08',
                'monomorphism': {
                    'count': 28,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 16, 18, 19, 21, 20, 23, 22, 24, 25, 27, 26],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {'g_class': 'C7', 'g_index': 2, 'g_symbol': 'C_7', 'h_index': 2, 'h_symbol': 'C_7'},
                        {'g_class': 'C2', 'g_index': 14, 'g_symbol': 'C_2', 'h_index': 14, 'h_symbol': 'C_2'}
                    ]
                },
                'normal': True,
                'normalizer_order': 56,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1h',
                        'terms': [{'irrep': 'E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E3h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3h',
                        'terms': [{'irrep': 'E3h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E5h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5h',
                        'terms': [{'irrep': 'E5h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E7h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E7h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E7h',
                        'terms': [{'irrep': '1E7h', 'multiplicity': 1}, {'irrep': '2E7h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E5h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E9h',
                        'terms': [{'irrep': 'E5h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E3h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E11h',
                        'terms': [{'irrep': 'E3h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E13h',
                        'terms': [{'irrep': 'E1h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2D7', 'index': 2, 'order': 28, 'symbol': '2D_7'},
                'transversal': [0, 28],
                'vector_subduction': 'rotation/D7h#/subduction_embeddings/embeddings/6/subduction'
            },
            {
                'class_size': 1,
                'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41],
                'id': 'n09',
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 6, 7, 10, 11, 12, 13, 8, 9, 4, 5, 28, 29, 30, 31, 34, 35, 38, 39, 40, 41, 36, 37, 32, 33],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {'g_class': 'C7', 'g_index': 2, 'g_symbol': 'C_7', 'h_index': 2, 'h_symbol': 'C_7'},
                        {
                            'g_class': 'sh',
                            'g_index': 28,
                            'g_symbol': 'sigma_h',
                            'h_index': 14,
                            'h_symbol': 'sigma_h'
                        }
                    ]
                },
                'normal': True,
                'normalizer_order': 56,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E1hp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'E1hpp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1h',
                        'terms': [{'irrep': 'E1hp', 'multiplicity': 1}, {'irrep': 'E1hpp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E3hp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'E3hpp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3h',
                        'terms': [{'irrep': 'E3hp', 'multiplicity': 1}, {'irrep': 'E3hpp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E5hp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'E5hpp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5h',
                        'terms': [{'irrep': 'E5hp', 'multiplicity': 1}, {'irrep': 'E5hpp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E7hp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'E7hpp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E7h',
                        'terms': [{'irrep': 'E7hp', 'multiplicity': 1}, {'irrep': 'E7hpp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E9hp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'E9hpp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E9h',
                        'terms': [{'irrep': 'E9hp', 'multiplicity': 1}, {'irrep': 'E9hpp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E11hp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'E11hpp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E11h',
                        'terms': [{'irrep': 'E11hp', 'multiplicity': 1}, {'irrep': 'E11hpp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E13hp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'E13hpp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E13h',
                        'terms': [{'irrep': 'E13hp', 'multiplicity': 1}, {'irrep': 'E13hpp', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C7h', 'index': 2, 'order': 28, 'symbol': '2C_7h'},
                'transversal': [0, 14],
                'vector_subduction': 'rotation/D7h#/subduction_embeddings/embeddings/7/subduction'
            },
            {
                'class_size': 1,
                'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55],
                'id': 'n10',
                'monomorphism': {
                    'count': 28,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 42, 43, 44, 45, 47, 46, 48, 49, 51, 50, 52, 53, 55, 54],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {'g_class': 'C7', 'g_index': 2, 'g_symbol': 'C_7', 'h_index': 2, 'h_symbol': 'C_7'},
                        {
                            'g_class': 'sv',
                            'g_index': 42,
                            'g_symbol': 'sigma_v',
                            'h_index': 14,
                            'h_symbol': 'sigma_v'
                        }
                    ]
                },
                'normal': True,
                'normalizer_order': 56,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1h',
                        'terms': [{'irrep': 'E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E3h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3h',
                        'terms': [{'irrep': 'E3h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E5h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5h',
                        'terms': [{'irrep': 'E5h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E7h',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E7h',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E7h',
                        'terms': [{'irrep': '1E7h', 'multiplicity': 1}, {'irrep': '2E7h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E5h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                    {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E9h',
                        'terms': [{'irrep': 'E5h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E3h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                    {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E11h',
                        'terms': [{'irrep': 'E3h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                    {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E13h',
                        'terms': [{'irrep': 'E1h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C7v', 'index': 2, 'order': 28, 'symbol': '2C_7v'},
                'transversal': [0, 14],
                'vector_subduction': 'rotation/D7h#/subduction_embeddings/embeddings/8/subduction'
            },
            {
                'class_size': 1,
                'elements': [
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
                    55
                ],
                'id': 'n11',
                'monomorphism': {
                    'count': 28,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [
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
                        55
                    ],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {'g_class': 'C7', 'g_index': 2, 'g_symbol': 'C_7', 'h_index': 2, 'h_symbol': 'C_7'},
                        {'g_class': 'C2', 'g_index': 14, 'g_symbol': 'C_2', 'h_index': 14, 'h_symbol': 'C_2'},
                        {
                            'g_class': 'sh',
                            'g_index': 28,
                            'g_symbol': 'sigma_h',
                            'h_index': 28,
                            'h_symbol': 'sigma_h'
                        }
                    ]
                },
                'normal': True,
                'normalizer_order': 56,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1h',
                        'terms': [{'irrep': 'E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E3h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3h',
                        'terms': [{'irrep': 'E3h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E5h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5h',
                        'terms': [{'irrep': 'E5h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E7h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E7h',
                        'terms': [{'irrep': 'E7h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E9h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E9h',
                        'terms': [{'irrep': 'E9h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E11h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E11h',
                        'terms': [{'irrep': 'E11h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E13h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E13h',
                        'terms': [{'irrep': 'E13h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2D7h', 'index': 1, 'order': 56, 'symbol': '2D_7h'},
                'transversal': [0],
                'vector_subduction': 'rotation/D7h#/subduction_embeddings/embeddings/9/subduction'
            }
        ],
        'embeddings_with_alternative_settings': 1
    },
    'subduction_parent': {
        'domain': 'half-integer J',
        'embedding': {'id': '2D_7h/standard'},
        'integer_J': 'rotation/D7h#/subduction_o3',
        'parities': {
            'g': {
                'increment': {'E11h': 2, 'E13h': 2, 'E1h': 2, 'E3h': 2, 'E5h': 2, 'E7h': 2, 'E9h': 2},
                'residues': [
                    {'E11h': 0, 'E13h': 0, 'E1h': 1, 'E3h': 0, 'E5h': 0, 'E7h': 0, 'E9h': 0},
                    {'E11h': 0, 'E13h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 0, 'E7h': 0, 'E9h': 0},
                    {'E11h': 0, 'E13h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 0, 'E9h': 0},
                    {'E11h': 0, 'E13h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 0},
                    {'E11h': 0, 'E13h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 2, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 2, 'E13h': 2, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 2, 'E13h': 2, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 2},
                    {'E11h': 2, 'E13h': 2, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 2, 'E9h': 2},
                    {'E11h': 2, 'E13h': 2, 'E1h': 1, 'E3h': 1, 'E5h': 2, 'E7h': 2, 'E9h': 2},
                    {'E11h': 2, 'E13h': 2, 'E1h': 1, 'E3h': 2, 'E5h': 2, 'E7h': 2, 'E9h': 2},
                    {'E11h': 2, 'E13h': 2, 'E1h': 2, 'E3h': 2, 'E5h': 2, 'E7h': 2, 'E9h': 2}
                ],
                'table': [
                    {'E11h': 0, 'E13h': 0, 'E1h': 1, 'E3h': 0, 'E5h': 0, 'E7h': 0, 'E9h': 0},
                    {'E11h': 0, 'E13h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 0, 'E7h': 0, 'E9h': 0},
                    {'E11h': 0, 'E13h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 0, 'E9h': 0},
                    {'E11h': 0, 'E13h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 0},
                    {'E11h': 0, 'E13h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 2, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 2, 'E13h': 2, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 2, 'E13h': 2, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 2},
                    {'E11h': 2, 'E13h': 2, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 2, 'E9h': 2},
                    {'E11h': 2, 'E13h': 2, 'E1h': 1, 'E3h': 1, 'E5h': 2, 'E7h': 2, 'E9h': 2},
                    {'E11h': 2, 'E13h': 2, 'E1h': 1, 'E3h': 2, 'E5h': 2, 'E7h': 2, 'E9h': 2},
                    {'E11h': 2, 'E13h': 2, 'E1h': 2, 'E3h': 2, 'E5h': 2, 'E7h': 2, 'E9h': 2},
                    {'E11h': 2, 'E13h': 2, 'E1h': 3, 'E3h': 2, 'E5h': 2, 'E7h': 2, 'E9h': 2},
                    {'E11h': 2, 'E13h': 2, 'E1h': 3, 'E3h': 3, 'E5h': 2, 'E7h': 2, 'E9h': 2},
                    {'E11h': 2, 'E13h': 2, 'E1h': 3, 'E3h': 3, 'E5h': 3, 'E7h': 2, 'E9h': 2},
                    {'E11h': 2, 'E13h': 2, 'E1h': 3, 'E3h': 3, 'E5h': 3, 'E7h': 3, 'E9h': 2},
                    {'E11h': 2, 'E13h': 2, 'E1h': 3, 'E3h': 3, 'E5h': 3, 'E7h': 3, 'E9h': 3},
                    {'E11h': 3, 'E13h': 2, 'E1h': 3, 'E3h': 3, 'E5h': 3, 'E7h': 3, 'E9h': 3},
                    {'E11h': 3, 'E13h': 3, 'E1h': 3, 'E3h': 3, 'E5h': 3, 'E7h': 3, 'E9h': 3}
                ]
            },
            'u': {
                'increment': {'E11h': 2, 'E13h': 2, 'E1h': 2, 'E3h': 2, 'E5h': 2, 'E7h': 2, 'E9h': 2},
                'residues': [
                    {'E11h': 0, 'E13h': 1, 'E1h': 0, 'E3h': 0, 'E5h': 0, 'E7h': 0, 'E9h': 0},
                    {'E11h': 1, 'E13h': 1, 'E1h': 0, 'E3h': 0, 'E5h': 0, 'E7h': 0, 'E9h': 0},
                    {'E11h': 1, 'E13h': 1, 'E1h': 0, 'E3h': 0, 'E5h': 0, 'E7h': 0, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 0, 'E3h': 0, 'E5h': 0, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 0, 'E3h': 0, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 0, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 2, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 2, 'E3h': 2, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 2, 'E3h': 2, 'E5h': 2, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 2, 'E3h': 2, 'E5h': 2, 'E7h': 2, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 2, 'E3h': 2, 'E5h': 2, 'E7h': 2, 'E9h': 2},
                    {'E11h': 2, 'E13h': 1, 'E1h': 2, 'E3h': 2, 'E5h': 2, 'E7h': 2, 'E9h': 2},
                    {'E11h': 2, 'E13h': 2, 'E1h': 2, 'E3h': 2, 'E5h': 2, 'E7h': 2, 'E9h': 2}
                ],
                'table': [
                    {'E11h': 0, 'E13h': 1, 'E1h': 0, 'E3h': 0, 'E5h': 0, 'E7h': 0, 'E9h': 0},
                    {'E11h': 1, 'E13h': 1, 'E1h': 0, 'E3h': 0, 'E5h': 0, 'E7h': 0, 'E9h': 0},
                    {'E11h': 1, 'E13h': 1, 'E1h': 0, 'E3h': 0, 'E5h': 0, 'E7h': 0, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 0, 'E3h': 0, 'E5h': 0, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 0, 'E3h': 0, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 0, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 2, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 2, 'E3h': 2, 'E5h': 1, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 2, 'E3h': 2, 'E5h': 2, 'E7h': 1, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 2, 'E3h': 2, 'E5h': 2, 'E7h': 2, 'E9h': 1},
                    {'E11h': 1, 'E13h': 1, 'E1h': 2, 'E3h': 2, 'E5h': 2, 'E7h': 2, 'E9h': 2},
                    {'E11h': 2, 'E13h': 1, 'E1h': 2, 'E3h': 2, 'E5h': 2, 'E7h': 2, 'E9h': 2},
                    {'E11h': 2, 'E13h': 2, 'E1h': 2, 'E3h': 2, 'E5h': 2, 'E7h': 2, 'E9h': 2},
                    {'E11h': 2, 'E13h': 3, 'E1h': 2, 'E3h': 2, 'E5h': 2, 'E7h': 2, 'E9h': 2},
                    {'E11h': 3, 'E13h': 3, 'E1h': 2, 'E3h': 2, 'E5h': 2, 'E7h': 2, 'E9h': 2},
                    {'E11h': 3, 'E13h': 3, 'E1h': 2, 'E3h': 2, 'E5h': 2, 'E7h': 2, 'E9h': 3},
                    {'E11h': 3, 'E13h': 3, 'E1h': 2, 'E3h': 2, 'E5h': 2, 'E7h': 3, 'E9h': 3},
                    {'E11h': 3, 'E13h': 3, 'E1h': 2, 'E3h': 2, 'E5h': 3, 'E7h': 3, 'E9h': 3},
                    {'E11h': 3, 'E13h': 3, 'E1h': 2, 'E3h': 3, 'E5h': 3, 'E7h': 3, 'E9h': 3},
                    {'E11h': 3, 'E13h': 3, 'E1h': 3, 'E3h': 3, 'E5h': 3, 'E7h': 3, 'E9h': 3}
                ]
            }
        },
        'period': 14,
        'twoJ_max_tabulated': 41
    },
    'subgroup_lattice': {
        'counts': {
            'double_classes': 11,
            'double_classes_by_order': {'1': 1, '14': 1, '2': 1, '28': 3, '4': 2, '56': 1, '7': 1, '8': 1},
            'g_classes': 12,
            'g_classes_by_order': {'1': 1, '14': 1, '2': 1, '28': 3, '4': 3, '56': 1, '7': 1, '8': 1},
            'subgroups': 30
        },
        'edges': [
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n00',
                'upper': 'n01',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0],
                    'lower_poles': [{'kind': 'none'}],
                    'lower_symbols': ['E'],
                    'upper_elements': [0, 1]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 7,
                'lower': 'n00',
                'upper': 'n05',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0],
                    'lower_poles': [{'kind': 'none'}],
                    'lower_symbols': ['E'],
                    'upper_elements': [0, 3, 5, 6, 8, 11, 13]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n01',
                'upper': 'n02',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1],
                    'lower_poles': [{'kind': 'none'}, {'kind': 'none'}],
                    'lower_symbols': ['E', 'bar E'],
                    'upper_elements': [0, 1, 14, 15]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n01',
                'upper': 'n03',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1],
                    'lower_poles': [{'kind': 'none'}, {'kind': 'none'}],
                    'lower_symbols': ['E', 'bar E'],
                    'upper_elements': [0, 1, 28, 29]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n01',
                'upper': 'n04',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1],
                    'lower_poles': [{'kind': 'none'}, {'kind': 'none'}],
                    'lower_symbols': ['E', 'bar E'],
                    'upper_elements': [0, 1, 42, 43]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 7,
                'lower': 'n01',
                'upper': 'n07',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1],
                    'lower_poles': [{'kind': 'none'}, {'kind': 'none'}],
                    'lower_symbols': ['E', 'bar E'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n02',
                'upper': 'n06',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 14, 15],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'kind': 'none'},
                        {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'bar E', 'C_2', 'bar C_2'],
                    'upper_elements': [0, 1, 14, 15, 28, 29, 42, 43]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 7,
                'lower': 'n02',
                'upper': 'n08',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 14, 15],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'kind': 'none'},
                        {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'bar E', 'C_2', 'bar C_2'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n03',
                'upper': 'n06',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 28, 29],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'kind': 'none'},
                        {
                            'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                            'kind': 'plane_normal'
                        }
                    ],
                    'lower_symbols': ['E', 'bar E', 'sigma_h', 'bar sigma_h'],
                    'upper_elements': [0, 1, 14, 15, 28, 29, 42, 43]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 7,
                'lower': 'n03',
                'upper': 'n09',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 28, 29],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'kind': 'none'},
                        {
                            'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                            'kind': 'plane_normal'
                        }
                    ],
                    'lower_symbols': ['E', 'bar E', 'sigma_h', 'bar sigma_h'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n04',
                'upper': 'n06',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 42, 43],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'kind': 'none'},
                        {
                            'cartesian': [Rational(0,1), Rational(1,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [Rational(0,1), Rational(1,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        }
                    ],
                    'lower_symbols': ['E', 'bar E', 'sigma_v', 'bar sigma_v'],
                    'upper_elements': [0, 1, 14, 15, 28, 29, 42, 43]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 7,
                'lower': 'n04',
                'upper': 'n10',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 42, 43],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'kind': 'none'},
                        {
                            'cartesian': [Rational(0,1), Rational(1,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [Rational(0,1), Rational(1,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        }
                    ],
                    'lower_symbols': ['E', 'bar E', 'sigma_v', 'bar sigma_v'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n05',
                'upper': 'n07',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 3, 5, 6, 8, 11, 13],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'bar C_7', 'bar C_7^6', 'C_7^2', 'C_7^5', 'bar C_7^3', 'bar C_7^4'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 7,
                'lower': 'n06',
                'upper': 'n11',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 14, 15, 28, 29, 42, 43],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'kind': 'none'},
                        {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                        {
                            'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [Rational(0,1), Rational(1,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [Rational(0,1), Rational(1,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        }
                    ],
                    'lower_symbols': ['E', 'bar E', 'C_2', 'bar C_2', 'sigma_h', 'bar sigma_h', 'sigma_v', 'bar sigma_v'],
                    'upper_elements': [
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
                        55
                    ]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n07',
                'upper': 'n08',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': [
                        'E',
                        'bar E',
                        'C_7',
                        'bar C_7',
                        'C_7^6',
                        'bar C_7^6',
                        'C_7^2',
                        'bar C_7^2',
                        'C_7^5',
                        'bar C_7^5',
                        'C_7^3',
                        'bar C_7^3',
                        'C_7^4',
                        'bar C_7^4'
                    ],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n07',
                'upper': 'n09',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': [
                        'E',
                        'bar E',
                        'C_7',
                        'bar C_7',
                        'C_7^6',
                        'bar C_7^6',
                        'C_7^2',
                        'bar C_7^2',
                        'C_7^5',
                        'bar C_7^5',
                        'C_7^3',
                        'bar C_7^3',
                        'C_7^4',
                        'bar C_7^4'
                    ],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n07',
                'upper': 'n10',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': [
                        'E',
                        'bar E',
                        'C_7',
                        'bar C_7',
                        'C_7^6',
                        'bar C_7^6',
                        'C_7^2',
                        'bar C_7^2',
                        'C_7^5',
                        'bar C_7^5',
                        'C_7^3',
                        'bar C_7^3',
                        'C_7^4',
                        'bar C_7^4'
                    ],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n08',
                'upper': 'n11',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                        {
                            'cartesian': [
                                (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                Rational(0,1)
                            ],
                            'kind': 'axis'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                Rational(0,1)
                            ],
                            'kind': 'axis'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            'kind': 'axis'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            'kind': 'axis'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            'kind': 'axis'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            'kind': 'axis'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            'kind': 'axis'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            'kind': 'axis'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            'kind': 'axis'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            'kind': 'axis'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                (Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28))),
                                Rational(0,1)
                            ],
                            'kind': 'axis'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                (Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28))),
                                Rational(0,1)
                            ],
                            'kind': 'axis'
                        }
                    ],
                    'lower_symbols': [
                        'E',
                        'bar E',
                        'C_7',
                        'bar C_7',
                        'C_7^6',
                        'bar C_7^6',
                        'C_7^2',
                        'bar C_7^2',
                        'C_7^5',
                        'bar C_7^5',
                        'C_7^3',
                        'bar C_7^3',
                        'C_7^4',
                        'bar C_7^4',
                        'C_2',
                        'bar C_2',
                        'C_2',
                        'bar C_2',
                        'C_2',
                        'bar C_2',
                        'C_2',
                        'bar C_2',
                        'C_2',
                        'bar C_2',
                        'C_2',
                        'bar C_2',
                        'C_2',
                        'bar C_2'
                    ],
                    'upper_elements': [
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
                        55
                    ]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n09',
                'upper': 'n11',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {
                            'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                            'kind': 'plane_normal'
                        },
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': [
                        'E',
                        'bar E',
                        'C_7',
                        'bar C_7',
                        'C_7^6',
                        'bar C_7^6',
                        'C_7^2',
                        'bar C_7^2',
                        'C_7^5',
                        'bar C_7^5',
                        'C_7^3',
                        'bar C_7^3',
                        'C_7^4',
                        'bar C_7^4',
                        'sigma_h',
                        'bar sigma_h',
                        'S_7',
                        'bar S_7',
                        'S_7^13',
                        'bar S_7^13',
                        'S_7^9',
                        'bar S_7^9',
                        'S_7^5',
                        'bar S_7^5',
                        'S_7^3',
                        'bar S_7^3',
                        'S_7^11',
                        'bar S_7^11'
                    ],
                    'upper_elements': [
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
                        55
                    ]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n10',
                'upper': 'n11',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {
                            'cartesian': [Rational(0,1), Rational(1,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [Rational(0,1), Rational(1,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                (Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                (Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                (Rational(1,2) + Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                (Rational(1,2) + Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                (Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                (Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        }
                    ],
                    'lower_symbols': [
                        'E',
                        'bar E',
                        'C_7',
                        'bar C_7',
                        'C_7^6',
                        'bar C_7^6',
                        'C_7^2',
                        'bar C_7^2',
                        'C_7^5',
                        'bar C_7^5',
                        'C_7^3',
                        'bar C_7^3',
                        'C_7^4',
                        'bar C_7^4',
                        'sigma_v',
                        'bar sigma_v',
                        'sigma_v',
                        'bar sigma_v',
                        'sigma_v',
                        'bar sigma_v',
                        'sigma_v',
                        'bar sigma_v',
                        'sigma_v',
                        'bar sigma_v',
                        'sigma_v',
                        'bar sigma_v',
                        'sigma_v',
                        'bar sigma_v'
                    ],
                    'upper_elements': [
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
                        55
                    ]
                }
            }
        ],
        'nodes': [
            {
                'centralizer': {
                    'elements': [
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
                        55
                    ],
                    'node': 'n11'
                },
                'class_size': 1,
                'double_class': 'C1',
                'double_symbol': 'C_1',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0]}],
                    'representative': {'class_ids': ['E'], 'elements': [0], 'poles': [{'kind': 'none'}], 'symbols': ['E']}
                },
                'id': 'n00',
                'index': 56,
                'normal': True,
                'normalizer': {
                    'elements': [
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
                        55
                    ],
                    'node': 'n11'
                },
                'normalizer_order': 56,
                'order': 1
            },
            {
                'centralizer': {
                    'elements': [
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
                        55
                    ],
                    'node': 'n11'
                },
                'class_size': 1,
                'double_class': '2C1',
                'double_symbol': '2C_1',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 1]}],
                    'representative': {
                        'class_ids': ['E', 'bE'],
                        'elements': [0, 1],
                        'poles': [{'kind': 'none'}, {'kind': 'none'}],
                        'symbols': ['E', 'bar E']
                    }
                },
                'id': 'n01',
                'index': 28,
                'normal': True,
                'normalizer': {
                    'elements': [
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
                        55
                    ],
                    'node': 'n11'
                },
                'normalizer_order': 56,
                'order': 2
            },
            {
                'centralizer': {'elements': [0, 1, 14, 15], 'node': 'n02'},
                'class_size': 7,
                'double_class': '2C2',
                'double_symbol': '2C_2',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 1, 14, 15]},
                        {'conjugator': 12, 'conjugator_symbol': 'C_7^4', 'elements': [0, 1, 16, 17]},
                        {'conjugator': 2, 'conjugator_symbol': 'C_7', 'elements': [0, 1, 18, 19]},
                        {'conjugator': 8, 'conjugator_symbol': 'C_7^5', 'elements': [0, 1, 20, 21]},
                        {'conjugator': 6, 'conjugator_symbol': 'C_7^2', 'elements': [0, 1, 22, 23]},
                        {'conjugator': 4, 'conjugator_symbol': 'C_7^6', 'elements': [0, 1, 24, 25]},
                        {'conjugator': 10, 'conjugator_symbol': 'C_7^3', 'elements': [0, 1, 26, 27]}
                    ],
                    'representative': {
                        'class_ids': ['C2', 'E', 'bE'],
                        'elements': [0, 1, 14, 15],
                        'poles': [
                            {'kind': 'none'},
                            {'kind': 'none'},
                            {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'bar E', 'C_2', 'bar C_2']
                    }
                },
                'id': 'n02',
                'index': 14,
                'normal': False,
                'normalizer': {'elements': [0, 1, 14, 15, 28, 29, 42, 43], 'node': 'n06'},
                'normalizer_order': 8,
                'order': 4
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41],
                    'node': 'n09'
                },
                'class_size': 1,
                'double_class': '2C1v',
                'double_symbol': '2C_s',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 1, 28, 29]}],
                    'representative': {
                        'class_ids': ['E', 'bE', 'sh'],
                        'elements': [0, 1, 28, 29],
                        'poles': [
                            {'kind': 'none'},
                            {'kind': 'none'},
                            {
                                'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                                'kind': 'plane_normal'
                            }
                        ],
                        'symbols': ['E', 'bar E', 'sigma_h', 'bar sigma_h']
                    }
                },
                'id': 'n03',
                'index': 14,
                'normal': True,
                'normalizer': {
                    'elements': [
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
                        55
                    ],
                    'node': 'n11'
                },
                'normalizer_order': 56,
                'order': 4
            },
            {
                'centralizer': {'elements': [0, 1, 42, 43], 'node': 'n04'},
                'class_size': 7,
                'double_class': '2C1v',
                'double_symbol': '2C_s',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 1, 42, 43]},
                        {'conjugator': 12, 'conjugator_symbol': 'C_7^4', 'elements': [0, 1, 44, 45]},
                        {'conjugator': 2, 'conjugator_symbol': 'C_7', 'elements': [0, 1, 46, 47]},
                        {'conjugator': 8, 'conjugator_symbol': 'C_7^5', 'elements': [0, 1, 48, 49]},
                        {'conjugator': 6, 'conjugator_symbol': 'C_7^2', 'elements': [0, 1, 50, 51]},
                        {'conjugator': 4, 'conjugator_symbol': 'C_7^6', 'elements': [0, 1, 52, 53]},
                        {'conjugator': 10, 'conjugator_symbol': 'C_7^3', 'elements': [0, 1, 54, 55]}
                    ],
                    'representative': {
                        'class_ids': ['E', 'bE', 'sv'],
                        'elements': [0, 1, 42, 43],
                        'poles': [
                            {'kind': 'none'},
                            {'kind': 'none'},
                            {
                                'cartesian': [Rational(0,1), Rational(1,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(0,1), Rational(1,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            }
                        ],
                        'symbols': ['E', 'bar E', 'sigma_v', 'bar sigma_v']
                    }
                },
                'id': 'n04',
                'index': 14,
                'normal': False,
                'normalizer': {'elements': [0, 1, 14, 15, 28, 29, 42, 43], 'node': 'n06'},
                'normalizer_order': 8,
                'order': 4
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41],
                    'node': 'n09'
                },
                'class_size': 1,
                'double_class': 'C7',
                'double_symbol': 'C_7',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 3, 5, 6, 8, 11, 13]}
                    ],
                    'representative': {
                        'class_ids': ['C72', 'E', 'bC7', 'bC73'],
                        'elements': [0, 3, 5, 6, 8, 11, 13],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'bar C_7', 'bar C_7^6', 'C_7^2', 'C_7^5', 'bar C_7^3', 'bar C_7^4']
                    }
                },
                'id': 'n05',
                'index': 8,
                'normal': True,
                'normalizer': {
                    'elements': [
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
                        55
                    ],
                    'node': 'n11'
                },
                'normalizer_order': 56,
                'order': 7
            },
            {
                'centralizer': {'elements': [0, 1], 'node': 'n01'},
                'class_size': 7,
                'double_class': '2C2v',
                'double_symbol': '2C_2v',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [0, 1, 14, 15, 28, 29, 42, 43]
                        },
                        {
                            'conjugator': 12,
                            'conjugator_symbol': 'C_7^4',
                            'elements': [0, 1, 16, 17, 28, 29, 44, 45]
                        },
                        {
                            'conjugator': 2,
                            'conjugator_symbol': 'C_7',
                            'elements': [0, 1, 18, 19, 28, 29, 46, 47]
                        },
                        {
                            'conjugator': 8,
                            'conjugator_symbol': 'C_7^5',
                            'elements': [0, 1, 20, 21, 28, 29, 48, 49]
                        },
                        {
                            'conjugator': 6,
                            'conjugator_symbol': 'C_7^2',
                            'elements': [0, 1, 22, 23, 28, 29, 50, 51]
                        },
                        {
                            'conjugator': 4,
                            'conjugator_symbol': 'C_7^6',
                            'elements': [0, 1, 24, 25, 28, 29, 52, 53]
                        },
                        {
                            'conjugator': 10,
                            'conjugator_symbol': 'C_7^3',
                            'elements': [0, 1, 26, 27, 28, 29, 54, 55]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C2', 'E', 'bE', 'sh', 'sv'],
                        'elements': [0, 1, 14, 15, 28, 29, 42, 43],
                        'poles': [
                            {'kind': 'none'},
                            {'kind': 'none'},
                            {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                            {
                                'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(0,1), Rational(1,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(0,1), Rational(1,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            }
                        ],
                        'symbols': ['E', 'bar E', 'C_2', 'bar C_2', 'sigma_h', 'bar sigma_h', 'sigma_v', 'bar sigma_v']
                    }
                },
                'id': 'n06',
                'index': 7,
                'normal': False,
                'normalizer': {'elements': [0, 1, 14, 15, 28, 29, 42, 43], 'node': 'n06'},
                'normalizer_order': 8,
                'order': 8
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41],
                    'node': 'n09'
                },
                'class_size': 1,
                'double_class': '2C7',
                'double_symbol': '2C_7',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C7', 'C72', 'C73', 'E', 'bC7', 'bC72', 'bC73', 'bE'],
                        'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
                        'poles': [
                            {'kind': 'none'},
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': [
                            'E',
                            'bar E',
                            'C_7',
                            'bar C_7',
                            'C_7^6',
                            'bar C_7^6',
                            'C_7^2',
                            'bar C_7^2',
                            'C_7^5',
                            'bar C_7^5',
                            'C_7^3',
                            'bar C_7^3',
                            'C_7^4',
                            'bar C_7^4'
                        ]
                    }
                },
                'id': 'n07',
                'index': 4,
                'normal': True,
                'normalizer': {
                    'elements': [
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
                        55
                    ],
                    'node': 'n11'
                },
                'normalizer_order': 56,
                'order': 14
            },
            {
                'centralizer': {'elements': [0, 1], 'node': 'n01'},
                'class_size': 1,
                'double_class': '2D7',
                'double_symbol': '2D_7',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C2', 'C7', 'C72', 'C73', 'E', 'bC7', 'bC72', 'bC73', 'bE'],
                        'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27],
                        'poles': [
                            {'kind': 'none'},
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            }
                        ],
                        'symbols': [
                            'E',
                            'bar E',
                            'C_7',
                            'bar C_7',
                            'C_7^6',
                            'bar C_7^6',
                            'C_7^2',
                            'bar C_7^2',
                            'C_7^5',
                            'bar C_7^5',
                            'C_7^3',
                            'bar C_7^3',
                            'C_7^4',
                            'bar C_7^4',
                            'C_2',
                            'bar C_2',
                            'C_2',
                            'bar C_2',
                            'C_2',
                            'bar C_2',
                            'C_2',
                            'bar C_2',
                            'C_2',
                            'bar C_2',
                            'C_2',
                            'bar C_2',
                            'C_2',
                            'bar C_2'
                        ]
                    }
                },
                'id': 'n08',
                'index': 2,
                'normal': True,
                'normalizer': {
                    'elements': [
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
                        55
                    ],
                    'node': 'n11'
                },
                'normalizer_order': 56,
                'order': 28
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41],
                    'node': 'n09'
                },
                'class_size': 1,
                'double_class': '2C7h',
                'double_symbol': '2C_7h',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C7', 'C72', 'C73', 'E', 'S7', 'S73', 'S75', 'bC7', 'bC72', 'bC73', 'bE', 'bS7', 'bS73', 'bS75', 'sh'],
                        'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41],
                        'poles': [
                            {'kind': 'none'},
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {
                                'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                                'kind': 'plane_normal'
                            },
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': [
                            'E',
                            'bar E',
                            'C_7',
                            'bar C_7',
                            'C_7^6',
                            'bar C_7^6',
                            'C_7^2',
                            'bar C_7^2',
                            'C_7^5',
                            'bar C_7^5',
                            'C_7^3',
                            'bar C_7^3',
                            'C_7^4',
                            'bar C_7^4',
                            'sigma_h',
                            'bar sigma_h',
                            'S_7',
                            'bar S_7',
                            'S_7^13',
                            'bar S_7^13',
                            'S_7^9',
                            'bar S_7^9',
                            'S_7^5',
                            'bar S_7^5',
                            'S_7^3',
                            'bar S_7^3',
                            'S_7^11',
                            'bar S_7^11'
                        ]
                    }
                },
                'id': 'n09',
                'index': 2,
                'normal': True,
                'normalizer': {
                    'elements': [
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
                        55
                    ],
                    'node': 'n11'
                },
                'normalizer_order': 56,
                'order': 28
            },
            {
                'centralizer': {'elements': [0, 1], 'node': 'n01'},
                'class_size': 1,
                'double_class': '2C7v',
                'double_symbol': '2C_7v',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C7', 'C72', 'C73', 'E', 'bC7', 'bC72', 'bC73', 'bE', 'sv'],
                        'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55],
                        'poles': [
                            {'kind': 'none'},
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {
                                'cartesian': [Rational(0,1), Rational(1,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(0,1), Rational(1,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    (Rational(1,2) + Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    (Rational(1,2) + Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            }
                        ],
                        'symbols': [
                            'E',
                            'bar E',
                            'C_7',
                            'bar C_7',
                            'C_7^6',
                            'bar C_7^6',
                            'C_7^2',
                            'bar C_7^2',
                            'C_7^5',
                            'bar C_7^5',
                            'C_7^3',
                            'bar C_7^3',
                            'C_7^4',
                            'bar C_7^4',
                            'sigma_v',
                            'bar sigma_v',
                            'sigma_v',
                            'bar sigma_v',
                            'sigma_v',
                            'bar sigma_v',
                            'sigma_v',
                            'bar sigma_v',
                            'sigma_v',
                            'bar sigma_v',
                            'sigma_v',
                            'bar sigma_v',
                            'sigma_v',
                            'bar sigma_v'
                        ]
                    }
                },
                'id': 'n10',
                'index': 2,
                'normal': True,
                'normalizer': {
                    'elements': [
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
                        55
                    ],
                    'node': 'n11'
                },
                'normalizer_order': 56,
                'order': 28
            },
            {
                'centralizer': {'elements': [0, 1], 'node': 'n01'},
                'class_size': 1,
                'double_class': '2D7h',
                'double_symbol': '2D_7h',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [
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
                                55
                            ]
                        }
                    ],
                    'representative': {
                        'class_ids': [
                            'C2',
                            'C7',
                            'C72',
                            'C73',
                            'E',
                            'S7',
                            'S73',
                            'S75',
                            'bC7',
                            'bC72',
                            'bC73',
                            'bE',
                            'bS7',
                            'bS73',
                            'bS75',
                            'sh',
                            'sv'
                        ],
                        'elements': [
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
                            55
                        ],
                        'poles': [
                            {'kind': 'none'},
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                                'kind': 'plane_normal'
                            },
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {
                                'cartesian': [Rational(0,1), Rational(1,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(0,1), Rational(1,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    (Rational(1,2) + Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    (Rational(1,2) + Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            }
                        ],
                        'symbols': [
                            'E',
                            'bar E',
                            'C_7',
                            'bar C_7',
                            'C_7^6',
                            'bar C_7^6',
                            'C_7^2',
                            'bar C_7^2',
                            'C_7^5',
                            'bar C_7^5',
                            'C_7^3',
                            'bar C_7^3',
                            'C_7^4',
                            'bar C_7^4',
                            'C_2',
                            'bar C_2',
                            'C_2',
                            'bar C_2',
                            'C_2',
                            'bar C_2',
                            'C_2',
                            'bar C_2',
                            'C_2',
                            'bar C_2',
                            'C_2',
                            'bar C_2',
                            'C_2',
                            'bar C_2',
                            'sigma_h',
                            'bar sigma_h',
                            'S_7',
                            'bar S_7',
                            'S_7^13',
                            'bar S_7^13',
                            'S_7^9',
                            'bar S_7^9',
                            'S_7^5',
                            'bar S_7^5',
                            'S_7^3',
                            'bar S_7^3',
                            'S_7^11',
                            'bar S_7^11',
                            'sigma_v',
                            'bar sigma_v',
                            'sigma_v',
                            'bar sigma_v',
                            'sigma_v',
                            'bar sigma_v',
                            'sigma_v',
                            'bar sigma_v',
                            'sigma_v',
                            'bar sigma_v',
                            'sigma_v',
                            'bar sigma_v',
                            'sigma_v',
                            'bar sigma_v'
                        ]
                    }
                },
                'id': 'n11',
                'index': 1,
                'normal': True,
                'normalizer': {
                    'elements': [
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
                        55
                    ],
                    'node': 'n11'
                },
                'normalizer_order': 56,
                'order': 56
            }
        ]
    },
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 5, '1,2': 0, '1,3': 11, '2,1': 0, '2,2': 14, '3,1': 11},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 8, '2,2': 14, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 5, '1,2': 8, '1,3': 11, '2,1': 8, '2,2': 14, '3,1': 11},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E1h',
            'series': {
                'axial': {
                    'denominator': [1, 1, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 1, 0, 0, 0, 0, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 8, '2,1': 0, '2,2': 10, '3,1': 8},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 1, '2,1': 5, '2,2': 10, '3,1': 1},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 8, '2,1': 5, '2,2': 10, '3,1': 8},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E3h',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 1, 1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 2, '1,3': 6, '2,1': 2, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 4, '2,1': 4, '2,2': 8, '3,1': 4},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E5h',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 1, 0, 0, 1, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E7h',
            'series': {
                'axial': {'denominator': [1, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [1, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 2, '1,3': 6, '2,1': 2, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 4, '2,1': 4, '2,2': 8, '3,1': 4},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E9h',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 1, 0, 0, 1, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 8, '2,1': 0, '2,2': 10, '3,1': 8},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 1, '2,1': 5, '2,2': 10, '3,1': 1},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 8, '2,1': 5, '2,2': 10, '3,1': 8},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E11h',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 1, 1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 5, '1,2': 0, '1,3': 11, '2,1': 0, '2,2': 14, '3,1': 11},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 8, '2,2': 14, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 5, '1,2': 8, '1,3': 11, '2,1': 8, '2,2': 14, '3,1': 11},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E13h',
            'series': {
                'axial': {
                    'denominator': [1, 1, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 1, 0, 0, 0, 0, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 5, '1,2': 0, '1,3': 11, '2,1': 0, '2,2': 14, '3,1': 11},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 8, '2,2': 14, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 5, '1,2': 8, '1,3': 11, '2,1': 8, '2,2': 14, '3,1': 11},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial': {
                    'denominator': [1, 1, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 1, 0, 0, 0, 0, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 14, '1,2': 0, '1,3': 37, '2,1': 0, '2,2': 46, '3,1': 37},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 1, '2,1': 25, '2,2': 46, '3,1': 1},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 14, '1,2': 25, '1,3': 37, '2,1': 25, '2,2': 46, '3,1': 37},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial': {
                    'denominator': [1, 1, 14],
                    'numerator': [2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [2, 0, 5, 0, 1, 3, 0, 5]}
            }
        }
    ]
}
