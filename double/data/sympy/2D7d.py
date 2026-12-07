# 2D7d (2D_7d): data/json/2D7d.json as a Python dict of SymPy values.
# Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors).
from sympy import I, Rational, S, exp, pi

o3d = {
    'character_table': {
        'class_count': 20,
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
                'ambivalent': False,
                'bar': False,
                'base_class': 'C2',
                'centralizer_order': 8,
                'display': '7C_{2}',
                'element_order': 4,
                'id': 'C2',
                'inverse_class': 'bC2',
                'label': '7C_2',
                'power_map': 'bE',
                'power_maps': {'2': 'bE', '7': 'bC2'},
                'size': 7,
                'su2_turn': [1, 2]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'C2',
                'centralizer_order': 8,
                'display': '7\\bar{C}_{2}',
                'element_order': 4,
                'id': 'bC2',
                'inverse_class': 'C2',
                'label': 'bar 7C_2',
                'power_map': 'bE',
                'power_maps': {'2': 'bE', '7': 'C2'},
                'size': 7,
                'su2_turn': [3, 2]
            },
            {
                'ambivalent': True,
                'bar': False,
                'base_class': 'i',
                'centralizer_order': 56,
                'display': 'i',
                'element_order': 2,
                'id': 'i',
                'inverse_class': 'i',
                'label': 'i',
                'power_map': 'E',
                'power_maps': {'2': 'E', '7': 'i'},
                'size': 1,
                'su2_turn': [0, 1]
            },
            {
                'ambivalent': True,
                'bar': True,
                'base_class': 'i',
                'centralizer_order': 56,
                'display': '\\bar{i}',
                'element_order': 2,
                'id': 'bi',
                'inverse_class': 'bi',
                'label': 'bar i',
                'power_map': 'E',
                'power_maps': {'2': 'E', '7': 'bi'},
                'size': 1,
                'su2_turn': [1, 1]
            },
            {
                'ambivalent': True,
                'bar': False,
                'base_class': 'S14',
                'centralizer_order': 28,
                'display': '2S_{14}',
                'element_order': 14,
                'id': 'S14',
                'inverse_class': 'S14',
                'label': '2S_14',
                'power_map': 'bC7',
                'power_maps': {'2': 'bC7', '7': 'bi'},
                'size': 2,
                'su2_turn': [11, 7]
            },
            {
                'ambivalent': True,
                'bar': True,
                'base_class': 'S14',
                'centralizer_order': 28,
                'display': '2\\bar{S}_{14}',
                'element_order': 14,
                'id': 'bS14',
                'inverse_class': 'bS14',
                'label': 'bar 2S_14',
                'power_map': 'bC7',
                'power_maps': {'2': 'bC7', '7': 'i'},
                'size': 2,
                'su2_turn': [4, 7]
            },
            {
                'ambivalent': True,
                'bar': False,
                'base_class': 'S143',
                'centralizer_order': 28,
                'display': '2S_{14}^{3}',
                'element_order': 14,
                'id': 'S143',
                'inverse_class': 'S143',
                'label': '2S_14^3',
                'power_map': 'bC73',
                'power_maps': {'2': 'bC73', '7': 'i'},
                'size': 2,
                'su2_turn': [12, 7]
            },
            {
                'ambivalent': True,
                'bar': True,
                'base_class': 'S143',
                'centralizer_order': 28,
                'display': '2\\bar{S}_{14}^{3}',
                'element_order': 14,
                'id': 'bS143',
                'inverse_class': 'bS143',
                'label': 'bar 2S_14^3',
                'power_map': 'bC73',
                'power_maps': {'2': 'bC73', '7': 'bi'},
                'size': 2,
                'su2_turn': [5, 7]
            },
            {
                'ambivalent': True,
                'bar': False,
                'base_class': 'S145',
                'centralizer_order': 28,
                'display': '2S_{14}^{5}',
                'element_order': 14,
                'id': 'S145',
                'inverse_class': 'S145',
                'label': '2S_14^5',
                'power_map': 'C72',
                'power_maps': {'2': 'C72', '7': 'bi'},
                'size': 2,
                'su2_turn': [13, 7]
            },
            {
                'ambivalent': True,
                'bar': True,
                'base_class': 'S145',
                'centralizer_order': 28,
                'display': '2\\bar{S}_{14}^{5}',
                'element_order': 14,
                'id': 'bS145',
                'inverse_class': 'bS145',
                'label': 'bar 2S_14^5',
                'power_map': 'C72',
                'power_maps': {'2': 'C72', '7': 'i'},
                'size': 2,
                'su2_turn': [6, 7]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'sd',
                'centralizer_order': 8,
                'display': '7\\sigma_{d}',
                'element_order': 4,
                'id': 'sd',
                'inverse_class': 'bsd',
                'label': '7sigma_d',
                'power_map': 'bE',
                'power_maps': {'2': 'bE', '7': 'bsd'},
                'size': 7,
                'su2_turn': [1, 2]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'sd',
                'centralizer_order': 8,
                'display': '7\\bar{\\sigma}_{d}',
                'element_order': 4,
                'id': 'bsd',
                'inverse_class': 'sd',
                'label': 'bar 7sigma_d',
                'power_map': 'bE',
                'power_maps': {'2': 'bE', '7': 'sd'},
                'size': 7,
                'su2_turn': [3, 2]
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
                    Rational(2,1),
                    Rational(-2,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    Rational(0,1),
                    Rational(0,1)
                ],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E_{1/2,g}',
                'frobenius_schur': -1,
                'id': 'E1hg',
                'image': '2D_7',
                'kernel': 'n02',
                'label': 'E_1/2,g',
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
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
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
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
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
                'mulliken': 'E_1/2,g',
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
                    Rational(2,1),
                    Rational(-2,1),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    Rational(0,1),
                    Rational(0,1)
                ],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E_{3/2,g}',
                'frobenius_schur': -1,
                'id': 'E3hg',
                'image': '2D_7',
                'kernel': 'n02',
                'label': 'E_3/2,g',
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
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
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
                'mulliken': 'E_3/2,g',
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
                    Rational(2,1),
                    Rational(-2,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    Rational(0,1),
                    Rational(0,1)
                ],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E_{5/2,g}',
                'frobenius_schur': -1,
                'id': 'E5hg',
                'image': '2D_7',
                'kernel': 'n02',
                'label': 'E_5/2,g',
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
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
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
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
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
                'mulliken': 'E_5/2,g',
                'pair_label': None,
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(1,1),
                    Rational(1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    Rational(1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(1,1),
                    Rational(1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                ],
                'conjugate_of': '2E7hg',
                'dim': 1,
                'display': '{}^{1}E_{7/2,g}',
                'frobenius_schur': 0,
                'id': '1E7hg',
                'image': 'C_4',
                'kernel': 'n10',
                'label': '1E_7/2,g',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': '1E_7/2,g',
                'pair_label': '1E_7/2,g 2E_7/2,g',
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(1,1),
                    Rational(1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    Rational(1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(1,1),
                    Rational(1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                ],
                'conjugate_of': '1E7hg',
                'dim': 1,
                'display': '{}^{2}E_{7/2,g}',
                'frobenius_schur': 0,
                'id': '2E7hg',
                'image': 'C_4',
                'kernel': 'n10',
                'label': '2E_7/2,g',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': '2E_7/2,g',
                'pair_label': '1E_7/2,g 2E_7/2,g',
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
                    Rational(-2,1),
                    Rational(2,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                    Rational(0,1),
                    Rational(0,1)
                ],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E_{1/2,u}',
                'frobenius_schur': -1,
                'id': 'E1hu',
                'image': '2D_7',
                'kernel': 'n03',
                'label': 'E_1/2,u',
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
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [[Rational(-1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]],
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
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
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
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
                        ]
                    ],
                    'construction': {
                        'method': 'wigner',
                        'note': 'D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity',
                        'parity': '-1',
                        'twoJ': 1,
                        'twoM': [-1, 1]
                    },
                    'dim': 2,
                    'unitary': True
                },
                'mulliken': 'E_1/2,u',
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
                    Rational(-2,1),
                    Rational(2,1),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    Rational(0,1),
                    Rational(0,1)
                ],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E_{3/2,u}',
                'frobenius_schur': -1,
                'id': 'E3hu',
                'image': '2D_7',
                'kernel': 'n03',
                'label': 'E_3/2,u',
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
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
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
                        [[Rational(-1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]],
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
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
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ]
                    ],
                    'construction': {
                        'method': 'wigner',
                        'note': 'D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity',
                        'parity': '-1',
                        'twoJ': 3,
                        'twoM': [-3, 3]
                    },
                    'dim': 2,
                    'unitary': True
                },
                'mulliken': 'E_3/2,u',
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
                    Rational(-2,1),
                    Rational(2,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    Rational(0,1),
                    Rational(0,1)
                ],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E_{5/2,u}',
                'frobenius_schur': -1,
                'id': 'E5hu',
                'image': '2D_7',
                'kernel': 'n03',
                'label': 'E_5/2,u',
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
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [[Rational(-1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]],
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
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
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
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
                            [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                        ]
                    ],
                    'construction': {
                        'method': 'wigner',
                        'note': 'D(u) = the submatrix of hat D^j(u) = p^[det = -1] D^j(U(u))^dagger on the kets |j, m>, 2m in twoM in this order, 2j = twoJ, p = parity',
                        'parity': '-1',
                        'twoJ': 5,
                        'twoM': [-5, 5]
                    },
                    'dim': 2,
                    'unitary': True
                },
                'mulliken': 'E_5/2,u',
                'pair_label': None,
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(1,1),
                    Rational(1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    Rational(-1,1),
                    Rational(1,1),
                    Rational(1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(1,1),
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                ],
                'conjugate_of': '2E7hu',
                'dim': 1,
                'display': '{}^{1}E_{7/2,u}',
                'frobenius_schur': 0,
                'id': '1E7hu',
                'image': 'C_4',
                'kernel': 'n11',
                'label': '1E_7/2,u',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': '1E_7/2,u',
                'pair_label': '1E_7/2,u 2E_7/2,u',
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(1,1),
                    Rational(1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    Rational(-1,1),
                    Rational(1,1),
                    Rational(1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(1,1),
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                ],
                'conjugate_of': '1E7hu',
                'dim': 1,
                'display': '{}^{2}E_{7/2,u}',
                'frobenius_schur': 0,
                'id': '2E7hu',
                'image': 'C_4',
                'kernel': 'n11',
                'label': '2E_7/2,u',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': '2E_7/2,u',
                'pair_label': '1E_7/2,u 2E_7/2,u',
                'spinor': True
            }
        ],
        'vector_irreps': 'rotation/D7d#/character_table/irreps'
    },
    'clebsch_gordan': {
        'irreps': [
            'A1g',
            'A2g',
            'E1g',
            'E2g',
            'E3g',
            'A1u',
            'A2u',
            'E1u',
            'E2u',
            'E3u',
            'E1hg',
            'E3hg',
            'E5hg',
            '1E7hg',
            '2E7hg',
            'E1hu',
            'E3hu',
            'E5hu',
            '1E7hu',
            '2E7hu'
        ],
        'kind': 'table',
        'products': [
            {
                'a': 'A1g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hg',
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
                'a': 'A1g',
                'b': 'E3hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hg',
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
                'a': 'A1g',
                'b': 'E5hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hg',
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
                'a': 'A1g',
                'b': '1E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E7hg',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': '2E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E7hg',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hu',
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
                'a': 'A1g',
                'b': 'E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hu',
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
                'a': 'A1g',
                'b': 'E5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hu',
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
                'a': 'A1g',
                'b': '1E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E7hu',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E7hu',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hg',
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
                'a': 'A2g',
                'b': 'E3hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hg',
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
                'a': 'A2g',
                'b': 'E5hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hg',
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
                'a': 'A2g',
                'b': '1E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E7hg',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': '2E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E7hg',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hu',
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
                'a': 'A2g',
                'b': 'E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hu',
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
                'a': 'A2g',
                'b': 'E5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hu',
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
                'a': 'A2g',
                'b': '1E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E7hu',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E7hu',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3hg',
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
                'a': 'E1g',
                'b': 'E3hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hg',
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
                'a': 'E1g',
                'b': 'E5hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': '1E7hg',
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
                        'c': '2E7hg',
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
                'a': 'E1g',
                'b': '1E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': '2E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3hu',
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
                'a': 'E1g',
                'b': 'E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hu',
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
                'a': 'E1g',
                'b': 'E5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': '1E7hu',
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
                        'c': '2E7hu',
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
                'a': 'E1g',
                'b': '1E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hg',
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
                'a': 'E2g',
                'b': 'E3hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': '1E7hg',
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
                        'c': '2E7hg',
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
                'a': 'E2g',
                'b': 'E5hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hg',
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
                'a': 'E2g',
                'b': '1E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': '2E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hu',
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
                'a': 'E2g',
                'b': 'E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': '1E7hu',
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
                        'c': '2E7hu',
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
                'a': 'E2g',
                'b': 'E5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hu',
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
                'a': 'E2g',
                'b': '1E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': '1E7hg',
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
                        'c': '2E7hg',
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
                'a': 'E3g',
                'b': 'E3hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hg',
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
                'a': 'E3g',
                'b': 'E5hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3hg',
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
                'a': 'E3g',
                'b': '1E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': '2E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': '1E7hu',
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
                        'c': '2E7hu',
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
                'a': 'E3g',
                'b': 'E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hu',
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
                'a': 'E3g',
                'b': 'E5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3hu',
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
                'a': 'E3g',
                'b': '1E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hu',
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
                'a': 'A1u',
                'b': 'E3hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hu',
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
                'a': 'A1u',
                'b': 'E5hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hu',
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
                'a': 'A1u',
                'b': '1E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E7hu',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': '2E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E7hu',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hg',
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
                'a': 'A1u',
                'b': 'E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hg',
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
                'a': 'A1u',
                'b': 'E5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hg',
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
                'a': 'A1u',
                'b': '1E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E7hg',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E7hg',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hu',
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
                'a': 'A2u',
                'b': 'E3hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hu',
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
                'a': 'A2u',
                'b': 'E5hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hu',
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
                'a': 'A2u',
                'b': '1E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E7hu',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': '2E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E7hu',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hg',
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
                'a': 'A2u',
                'b': 'E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hg',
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
                'a': 'A2u',
                'b': 'E5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hg',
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
                'a': 'A2u',
                'b': '1E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E7hg',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E7hg',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E3hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E5hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': '1E7hu',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': '2E7hu',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(-1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': '1E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': '2E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': '1E7hg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': '2E7hg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(-1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': '1E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E3hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': '1E7hu',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': '2E7hu',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(-1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E5hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hu',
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
                'a': 'E2u',
                'b': '1E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': '2E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': '1E7hg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': '2E7hg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(-1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hg',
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
                'a': 'E2u',
                'b': '1E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': '1E7hu',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': '2E7hu',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(-1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': 'E3hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hu',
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
                'a': 'E3u',
                'b': 'E5hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3hu',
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
                'a': 'E3u',
                'b': '1E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': '2E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': '1E7hg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': '2E7hg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(-1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': 'E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hg',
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
                'a': 'E3u',
                'b': 'E5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3hg',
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
                'a': 'E3u',
                'b': '1E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E1hg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1g',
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
                        'c': 'A2g',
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
                        'c': 'E1g',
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
                'a': 'E1hg',
                'b': 'E3hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E2g',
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
                'a': 'E1hg',
                'b': 'E5hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3g',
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
                'a': 'E1hg',
                'b': '1E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': '2E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1u',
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
                        'c': 'A2u',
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
                        'c': 'E1u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E2u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E3hg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1g',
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
                        'c': 'A2g',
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
                        'c': 'E3g',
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
                'a': 'E3hg',
                'b': 'E5hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3g',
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
                'a': 'E3hg',
                'b': '1E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': '2E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E2u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E3hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1u',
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
                        'c': 'A2u',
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
                        'c': 'E3u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3u',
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
                'a': 'E3hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E5hg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1g',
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
                        'c': 'A2g',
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
                        'c': 'E2g',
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
                'a': 'E5hg',
                'b': '1E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': '2E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3u',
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
                'a': 'E5hg',
                'b': 'E5hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1u',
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
                        'c': 'A2u',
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
                        'c': 'E2u',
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
                'a': 'E5hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '1E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'A2g',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '2E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'A1g',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3u',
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
                'a': '1E7hg',
                'b': 'E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2u',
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
                'a': '1E7hg',
                'b': 'E5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1u',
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
                'a': '1E7hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'A2u',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'A1u',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '2E7hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'A2g',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3u',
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
                'a': '2E7hg',
                'b': 'E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2u',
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
                'a': '2E7hg',
                'b': 'E5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1u',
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
                'a': '2E7hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'A1u',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'A2u',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1g',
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
                        'c': 'A2g',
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
                        'c': 'E1g',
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
                'a': 'E1hu',
                'b': 'E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E2g',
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
                'a': 'E1hu',
                'b': 'E5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3g',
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
                'a': 'E1hu',
                'b': '1E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hu',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hu',
                'b': 'E3hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1g',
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
                        'c': 'A2g',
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
                        'c': 'E3g',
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
                'a': 'E3hu',
                'b': 'E5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3g',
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
                'a': 'E3hu',
                'b': '1E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hu',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hu',
                'b': 'E5hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1g',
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
                        'c': 'A2g',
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
                        'c': 'E2g',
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
                'a': 'E5hu',
                'b': '1E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hu',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hu',
                'b': '1E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'A2g',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hu',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'A1g',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hu',
                'b': '2E7hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'A2g',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            }
        ],
        'vector_products': 'rotation/D7d#/clebsch_gordan/products'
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
                'class_label': '7C_2',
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
                'class_id': 'bC2',
                'class_label': 'bar 7C_2',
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
                'class_label': '7C_2',
                'euler_sign': -1,
                'index': 16,
                'inverse': 17,
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))],
                    [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': 1,
                'su2_turn': [3, 2],
                'symbol': 'C_2'
            },
            {
                'bar': 1,
                'base': 8,
                'class_id': 'bC2',
                'class_label': 'bar 7C_2',
                'euler_sign': 1,
                'index': 17,
                'inverse': 16,
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))],
                    [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': 1,
                'su2_turn': [1, 2],
                'symbol': 'bar C_2'
            },
            {
                'bar': 0,
                'base': 9,
                'class_id': 'C2',
                'class_label': '7C_2',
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
                'class_id': 'bC2',
                'class_label': 'bar 7C_2',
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
                'class_label': '7C_2',
                'euler_sign': -1,
                'index': 20,
                'inverse': 21,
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
                'symbol': 'C_2'
            },
            {
                'bar': 1,
                'base': 10,
                'class_id': 'bC2',
                'class_label': 'bar 7C_2',
                'euler_sign': 1,
                'index': 21,
                'inverse': 20,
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
                'symbol': 'bar C_2'
            },
            {
                'bar': 0,
                'base': 11,
                'class_id': 'C2',
                'class_label': '7C_2',
                'euler_sign': 1,
                'index': 22,
                'inverse': 23,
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
                'symbol': 'C_2'
            },
            {
                'bar': 1,
                'base': 11,
                'class_id': 'bC2',
                'class_label': 'bar 7C_2',
                'euler_sign': -1,
                'index': 23,
                'inverse': 22,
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
                'symbol': 'bar C_2'
            },
            {
                'bar': 0,
                'base': 12,
                'class_id': 'C2',
                'class_label': '7C_2',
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
                'class_id': 'bC2',
                'class_label': 'bar 7C_2',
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
                'class_label': '7C_2',
                'euler_sign': 1,
                'index': 26,
                'inverse': 27,
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                    [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': 1,
                'su2_turn': [3, 2],
                'symbol': 'C_2'
            },
            {
                'bar': 1,
                'base': 13,
                'class_id': 'bC2',
                'class_label': 'bar 7C_2',
                'euler_sign': -1,
                'index': 27,
                'inverse': 26,
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                    [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': 1,
                'su2_turn': [1, 2],
                'symbol': 'bar C_2'
            },
            {
                'bar': 0,
                'base': 14,
                'class_id': 'i',
                'class_label': 'i',
                'euler_sign': 1,
                'index': 28,
                'inverse': 28,
                'matrix': [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                'order': 2,
                'parity': -1,
                'su2_turn': [0, 1],
                'symbol': 'i'
            },
            {
                'bar': 1,
                'base': 14,
                'class_id': 'bi',
                'class_label': 'bar i',
                'euler_sign': -1,
                'index': 29,
                'inverse': 29,
                'matrix': [[Rational(-1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]],
                'order': 2,
                'parity': -1,
                'su2_turn': [1, 1],
                'symbol': 'bar i'
            },
            {
                'bar': 0,
                'base': 15,
                'class_id': 'S14',
                'class_label': '2S_14',
                'euler_sign': 1,
                'index': 30,
                'inverse': 32,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(2,7)))]
                ],
                'order': 14,
                'parity': -1,
                'su2_turn': [11, 7],
                'symbol': 'S_14'
            },
            {
                'bar': 1,
                'base': 15,
                'class_id': 'bS14',
                'class_label': 'bar 2S_14',
                'euler_sign': -1,
                'index': 31,
                'inverse': 33,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(5,7))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,7)))]
                ],
                'order': 14,
                'parity': -1,
                'su2_turn': [4, 7],
                'symbol': 'bar S_14'
            },
            {
                'bar': 0,
                'base': 16,
                'class_id': 'S14',
                'class_label': '2S_14',
                'euler_sign': 1,
                'index': 32,
                'inverse': 30,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,7)))]
                ],
                'order': 14,
                'parity': -1,
                'su2_turn': [3, 7],
                'symbol': 'S_14^13'
            },
            {
                'bar': 1,
                'base': 16,
                'class_id': 'bS14',
                'class_label': 'bar 2S_14',
                'euler_sign': -1,
                'index': 33,
                'inverse': 31,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(2,7))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,7)))]
                ],
                'order': 14,
                'parity': -1,
                'su2_turn': [10, 7],
                'symbol': 'bar S_14^13'
            },
            {
                'bar': 0,
                'base': 17,
                'class_id': 'S143',
                'class_label': '2S_14^3',
                'euler_sign': 1,
                'index': 34,
                'inverse': 36,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                    ]
                ],
                'order': 14,
                'parity': -1,
                'su2_turn': [12, 7],
                'symbol': 'S_14^3'
            },
            {
                'bar': 1,
                'base': 17,
                'class_id': 'bS143',
                'class_label': 'bar 2S_14^3',
                'euler_sign': -1,
                'index': 35,
                'inverse': 37,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(1,7))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                    ]
                ],
                'order': 14,
                'parity': -1,
                'su2_turn': [5, 7],
                'symbol': 'bar S_14^3'
            },
            {
                'bar': 0,
                'base': 18,
                'class_id': 'S143',
                'class_label': '2S_14^3',
                'euler_sign': 1,
                'index': 36,
                'inverse': 34,
                'matrix': [
                    [
                        (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,7)))]
                ],
                'order': 14,
                'parity': -1,
                'su2_turn': [2, 7],
                'symbol': 'S_14^11'
            },
            {
                'bar': 1,
                'base': 18,
                'class_id': 'bS143',
                'class_label': 'bar 2S_14^3',
                'euler_sign': -1,
                'index': 37,
                'inverse': 35,
                'matrix': [
                    [
                        (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,7)))]
                ],
                'order': 14,
                'parity': -1,
                'su2_turn': [9, 7],
                'symbol': 'bar S_14^11'
            },
            {
                'bar': 0,
                'base': 19,
                'class_id': 'S145',
                'class_label': '2S_14^5',
                'euler_sign': 1,
                'index': 38,
                'inverse': 40,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,7)))]
                ],
                'order': 14,
                'parity': -1,
                'su2_turn': [13, 7],
                'symbol': 'S_14^5'
            },
            {
                'bar': 1,
                'base': 19,
                'class_id': 'bS145',
                'class_label': 'bar 2S_14^5',
                'euler_sign': -1,
                'index': 39,
                'inverse': 41,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(4,7))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,7)))]
                ],
                'order': 14,
                'parity': -1,
                'su2_turn': [6, 7],
                'symbol': 'bar S_14^5'
            },
            {
                'bar': 0,
                'base': 20,
                'class_id': 'S145',
                'class_label': '2S_14^5',
                'euler_sign': 1,
                'index': 40,
                'inverse': 38,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(4,7)))]
                ],
                'order': 14,
                'parity': -1,
                'su2_turn': [1, 7],
                'symbol': 'S_14^9'
            },
            {
                'bar': 1,
                'base': 20,
                'class_id': 'bS145',
                'class_label': 'bar 2S_14^5',
                'euler_sign': -1,
                'index': 41,
                'inverse': 39,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(3,7))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,7)))]
                ],
                'order': 14,
                'parity': -1,
                'su2_turn': [8, 7],
                'symbol': 'bar S_14^9'
            },
            {
                'bar': 0,
                'base': 21,
                'class_id': 'sd',
                'class_label': '7sigma_d',
                'euler_sign': -1,
                'index': 42,
                'inverse': 43,
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,28)))],
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                        Rational(0,1)
                    ]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [1, 2],
                'symbol': 'sigma_d'
            },
            {
                'bar': 1,
                'base': 21,
                'class_id': 'bsd',
                'class_label': 'bar 7sigma_d',
                'euler_sign': 1,
                'index': 43,
                'inverse': 42,
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,28)))],
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                        Rational(0,1)
                    ]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [3, 2],
                'symbol': 'bar sigma_d'
            },
            {
                'bar': 0,
                'base': 22,
                'class_id': 'sd',
                'class_label': '7sigma_d',
                'euler_sign': 1,
                'index': 44,
                'inverse': 45,
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,28)))],
                    [(Rational(1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [3, 2],
                'symbol': 'sigma_d'
            },
            {
                'bar': 1,
                'base': 22,
                'class_id': 'bsd',
                'class_label': 'bar 7sigma_d',
                'euler_sign': -1,
                'index': 45,
                'inverse': 44,
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))],
                    [(Rational(-1,1)*exp(2*pi*I*Rational(11,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [1, 2],
                'symbol': 'bar sigma_d'
            },
            {
                'bar': 0,
                'base': 23,
                'class_id': 'sd',
                'class_label': '7sigma_d',
                'euler_sign': -1,
                'index': 46,
                'inverse': 47,
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))],
                    [(Rational(-1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [1, 2],
                'symbol': 'sigma_d'
            },
            {
                'bar': 1,
                'base': 23,
                'class_id': 'bsd',
                'class_label': 'bar 7sigma_d',
                'euler_sign': 1,
                'index': 47,
                'inverse': 46,
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,28)))],
                    [(Rational(1,1)*exp(2*pi*I*Rational(9,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [3, 2],
                'symbol': 'bar sigma_d'
            },
            {
                'bar': 0,
                'base': 24,
                'class_id': 'sd',
                'class_label': '7sigma_d',
                'euler_sign': 1,
                'index': 48,
                'inverse': 49,
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))],
                    [(Rational(1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [3, 2],
                'symbol': 'sigma_d'
            },
            {
                'bar': 1,
                'base': 24,
                'class_id': 'bsd',
                'class_label': 'bar 7sigma_d',
                'euler_sign': -1,
                'index': 49,
                'inverse': 48,
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))],
                    [(Rational(-1,1)*exp(2*pi*I*Rational(1,4))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [1, 2],
                'symbol': 'bar sigma_d'
            },
            {
                'bar': 0,
                'base': 25,
                'class_id': 'sd',
                'class_label': '7sigma_d',
                'euler_sign': 1,
                'index': 50,
                'inverse': 51,
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))],
                    [(Rational(-1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [1, 2],
                'symbol': 'sigma_d'
            },
            {
                'bar': 1,
                'base': 25,
                'class_id': 'bsd',
                'class_label': 'bar 7sigma_d',
                'euler_sign': -1,
                'index': 51,
                'inverse': 50,
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,28)))],
                    [(Rational(1,1)*exp(2*pi*I*Rational(5,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [3, 2],
                'symbol': 'bar sigma_d'
            },
            {
                'bar': 0,
                'base': 26,
                'class_id': 'sd',
                'class_label': '7sigma_d',
                'euler_sign': -1,
                'index': 52,
                'inverse': 53,
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,28)))],
                    [(Rational(1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [3, 2],
                'symbol': 'sigma_d'
            },
            {
                'bar': 1,
                'base': 26,
                'class_id': 'bsd',
                'class_label': 'bar 7sigma_d',
                'euler_sign': 1,
                'index': 53,
                'inverse': 52,
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))],
                    [(Rational(-1,1)*exp(2*pi*I*Rational(3,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [1, 2],
                'symbol': 'bar sigma_d'
            },
            {
                'bar': 0,
                'base': 27,
                'class_id': 'sd',
                'class_label': '7sigma_d',
                'euler_sign': 1,
                'index': 54,
                'inverse': 55,
                'matrix': [
                    [
                        Rational(0,1),
                        (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28)))
                    ],
                    [(Rational(-1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [1, 2],
                'symbol': 'sigma_d'
            },
            {
                'bar': 1,
                'base': 27,
                'class_id': 'bsd',
                'class_label': 'bar 7sigma_d',
                'euler_sign': -1,
                'index': 55,
                'inverse': 54,
                'matrix': [
                    [
                        Rational(0,1),
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28)))
                    ],
                    [(Rational(1,1)*exp(2*pi*I*Rational(1,28))), Rational(0,1)]
                ],
                'order': 4,
                'parity': -1,
                'su2_turn': [3, 2],
                'symbol': 'bar sigma_d'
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
                23,
                22,
                25,
                24,
                40,
                41,
                34,
                35,
                31,
                30,
                38,
                39,
                32,
                33,
                28,
                29,
                36,
                37,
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
                51,
                50,
                53,
                52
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
                22,
                23,
                24,
                25,
                41,
                40,
                35,
                34,
                30,
                31,
                39,
                38,
                33,
                32,
                29,
                28,
                37,
                36,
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
                50,
                51,
                52,
                53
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
                15,
                14,
                38,
                39,
                33,
                32,
                36,
                37,
                30,
                31,
                40,
                41,
                34,
                35,
                28,
                29,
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
                43,
                42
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
                14,
                15,
                39,
                38,
                32,
                33,
                37,
                36,
                31,
                30,
                41,
                40,
                35,
                34,
                29,
                28,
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
                42,
                43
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
                18,
                19,
                20,
                21,
                22,
                23,
                36,
                37,
                38,
                39,
                35,
                34,
                28,
                29,
                31,
                30,
                40,
                41,
                32,
                33,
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
                19,
                18,
                21,
                20,
                23,
                22,
                37,
                36,
                39,
                38,
                34,
                35,
                29,
                28,
                30,
                31,
                41,
                40,
                33,
                32,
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
                34,
                35,
                37,
                36,
                40,
                41,
                33,
                32,
                28,
                29,
                30,
                31,
                38,
                39,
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
                43,
                44,
                45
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
                35,
                34,
                36,
                37,
                41,
                40,
                32,
                33,
                29,
                28,
                31,
                30,
                39,
                38,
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
                42,
                45,
                44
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
                18,
                21,
                20,
                32,
                33,
                28,
                29,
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
                48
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
                19,
                20,
                21,
                33,
                32,
                29,
                28,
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
                49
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
                18,
                30,
                31,
                41,
                40,
                28,
                29,
                37,
                36,
                38,
                39,
                33,
                32,
                34,
                35,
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
                19,
                31,
                30,
                40,
                41,
                29,
                28,
                36,
                37,
                39,
                38,
                32,
                33,
                35,
                34,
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
                44,
                45,
                46,
                47
            ],
            [
                14,
                15,
                17,
                16,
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
                1,
                0,
                2,
                3,
                7,
                6,
                10,
                11,
                12,
                13,
                9,
                8,
                4,
                5,
                49,
                48,
                42,
                43,
                54,
                55,
                45,
                44,
                53,
                52,
                46,
                47,
                50,
                51,
                31,
                30,
                34,
                35,
                39,
                38,
                28,
                29,
                41,
                40,
                36,
                37,
                33,
                32
            ],
            [
                15,
                14,
                16,
                17,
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
                0,
                1,
                3,
                2,
                6,
                7,
                11,
                10,
                13,
                12,
                8,
                9,
                5,
                4,
                48,
                49,
                43,
                42,
                55,
                54,
                44,
                45,
                52,
                53,
                47,
                46,
                51,
                50,
                30,
                31,
                35,
                34,
                38,
                39,
                29,
                28,
                40,
                41,
                37,
                36,
                32,
                33
            ],
            [
                16,
                17,
                19,
                18,
                15,
                14,
                20,
                21,
                26,
                27,
                23,
                22,
                25,
                24,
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
                12,
                13,
                9,
                8,
                51,
                50,
                44,
                45,
                42,
                43,
                47,
                46,
                55,
                54,
                48,
                49,
                52,
                53,
                33,
                32,
                31,
                30,
                34,
                35,
                39,
                38,
                28,
                29,
                41,
                40,
                36,
                37
            ],
            [
                17,
                16,
                18,
                19,
                14,
                15,
                21,
                20,
                27,
                26,
                22,
                23,
                24,
                25,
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
                13,
                12,
                8,
                9,
                50,
                51,
                45,
                44,
                43,
                42,
                46,
                47,
                54,
                55,
                49,
                48,
                53,
                52,
                32,
                33,
                30,
                31,
                35,
                34,
                38,
                39,
                29,
                28,
                40,
                41,
                37,
                36
            ],
            [
                18,
                19,
                21,
                20,
                17,
                16,
                22,
                23,
                14,
                15,
                25,
                24,
                27,
                26,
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
                12,
                13,
                53,
                52,
                46,
                47,
                44,
                45,
                49,
                48,
                43,
                42,
                50,
                51,
                54,
                55,
                36,
                37,
                33,
                32,
                31,
                30,
                34,
                35,
                39,
                38,
                28,
                29,
                41,
                40
            ],
            [
                19,
                18,
                20,
                21,
                16,
                17,
                23,
                22,
                15,
                14,
                24,
                25,
                26,
                27,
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
                13,
                12,
                52,
                53,
                47,
                46,
                45,
                44,
                48,
                49,
                42,
                43,
                51,
                50,
                55,
                54,
                37,
                36,
                32,
                33,
                30,
                31,
                35,
                34,
                38,
                39,
                29,
                28,
                40,
                41
            ],
            [
                20,
                21,
                23,
                22,
                19,
                18,
                24,
                25,
                16,
                17,
                27,
                26,
                15,
                14,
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
                55,
                54,
                48,
                49,
                46,
                47,
                51,
                50,
                45,
                44,
                52,
                53,
                42,
                43,
                41,
                40,
                36,
                37,
                33,
                32,
                31,
                30,
                34,
                35,
                39,
                38,
                28,
                29
            ],
            [
                21,
                20,
                22,
                23,
                18,
                19,
                25,
                24,
                17,
                16,
                26,
                27,
                14,
                15,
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
                54,
                55,
                49,
                48,
                47,
                46,
                50,
                51,
                44,
                45,
                53,
                52,
                43,
                42,
                40,
                41,
                37,
                36,
                32,
                33,
                30,
                31,
                35,
                34,
                38,
                39,
                29,
                28
            ],
            [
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
                15,
                14,
                17,
                16,
                10,
                11,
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
                43,
                42,
                50,
                51,
                48,
                49,
                53,
                52,
                47,
                46,
                54,
                55,
                44,
                45,
                28,
                29,
                41,
                40,
                36,
                37,
                33,
                32,
                31,
                30,
                34,
                35,
                39,
                38
            ],
            [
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
                14,
                15,
                16,
                17,
                11,
                10,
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
                42,
                43,
                51,
                50,
                49,
                48,
                52,
                53,
                46,
                47,
                55,
                54,
                45,
                44,
                29,
                28,
                40,
                41,
                37,
                36,
                32,
                33,
                30,
                31,
                35,
                34,
                38,
                39
            ],
            [
                24,
                25,
                27,
                26,
                23,
                22,
                14,
                15,
                20,
                21,
                17,
                16,
                19,
                18,
                7,
                6,
                10,
                11,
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
                45,
                44,
                52,
                53,
                50,
                51,
                55,
                54,
                49,
                48,
                42,
                43,
                46,
                47,
                39,
                38,
                28,
                29,
                41,
                40,
                36,
                37,
                33,
                32,
                31,
                30,
                34,
                35
            ],
            [
                25,
                24,
                26,
                27,
                22,
                23,
                15,
                14,
                21,
                20,
                16,
                17,
                18,
                19,
                6,
                7,
                11,
                10,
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
                44,
                45,
                53,
                52,
                51,
                50,
                54,
                55,
                48,
                49,
                43,
                42,
                47,
                46,
                38,
                39,
                29,
                28,
                40,
                41,
                37,
                36,
                32,
                33,
                30,
                31,
                35,
                34
            ],
            [
                26,
                27,
                15,
                14,
                25,
                24,
                16,
                17,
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
                10,
                11,
                12,
                13,
                9,
                8,
                4,
                5,
                1,
                0,
                47,
                46,
                54,
                55,
                52,
                53,
                43,
                42,
                51,
                50,
                44,
                45,
                48,
                49,
                34,
                35,
                39,
                38,
                28,
                29,
                41,
                40,
                36,
                37,
                33,
                32,
                31,
                30
            ],
            [
                27,
                26,
                14,
                15,
                24,
                25,
                17,
                16,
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
                11,
                10,
                13,
                12,
                8,
                9,
                5,
                4,
                0,
                1,
                46,
                47,
                55,
                54,
                53,
                52,
                42,
                43,
                50,
                51,
                45,
                44,
                49,
                48,
                35,
                34,
                38,
                39,
                29,
                28,
                40,
                41,
                37,
                36,
                32,
                33,
                30,
                31
            ],
            [
                28,
                29,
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
                45,
                44,
                47,
                46,
                0,
                1,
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
                29,
                28,
                41,
                40,
                39,
                38,
                37,
                36,
                35,
                34,
                33,
                32,
                31,
                30,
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
                44,
                45,
                46,
                47,
                1,
                0,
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
                19,
                20,
                21
            ],
            [
                30,
                31,
                34,
                35,
                33,
                32,
                38,
                39,
                37,
                36,
                28,
                29,
                41,
                40,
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
                50,
                51,
                52,
                53,
                12,
                13,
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
                27
            ],
            [
                31,
                30,
                35,
                34,
                32,
                33,
                39,
                38,
                36,
                37,
                29,
                28,
                40,
                41,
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
                51,
                50,
                53,
                52,
                13,
                12,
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
                26
            ],
            [
                32,
                33,
                31,
                30,
                36,
                37,
                35,
                34,
                40,
                41,
                39,
                38,
                28,
                29,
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
                10,
                11,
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
                14,
                15
            ],
            [
                33,
                32,
                30,
                31,
                37,
                36,
                34,
                35,
                41,
                40,
                38,
                39,
                29,
                28,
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
                11,
                10,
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
                28,
                29,
                33,
                32,
                40,
                41,
                37,
                36,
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
                51,
                50,
                8,
                9,
                7,
                6,
                2,
                3,
                11,
                10,
                0,
                1,
                12,
                13,
                4,
                5,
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
                23,
                22,
                25,
                24
            ],
            [
                35,
                34,
                39,
                38,
                31,
                30,
                29,
                28,
                32,
                33,
                41,
                40,
                36,
                37,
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
                50,
                51,
                9,
                8,
                6,
                7,
                3,
                2,
                10,
                11,
                1,
                0,
                13,
                12,
                5,
                4,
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
                22,
                23,
                24,
                25
            ],
            [
                36,
                37,
                32,
                33,
                40,
                41,
                31,
                30,
                28,
                29,
                35,
                34,
                38,
                39,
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
                43,
                42,
                6,
                7,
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
                10,
                11,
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
                15,
                14,
                17,
                16
            ],
            [
                37,
                36,
                33,
                32,
                41,
                40,
                30,
                31,
                29,
                28,
                34,
                35,
                39,
                38,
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
                42,
                43,
                7,
                6,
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
                11,
                10,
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
                14,
                15,
                16,
                17
            ],
            [
                38,
                39,
                28,
                29,
                34,
                35,
                40,
                41,
                30,
                31,
                36,
                37,
                33,
                32,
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
                4,
                5,
                11,
                10,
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
                21,
                22,
                23
            ],
            [
                39,
                38,
                29,
                28,
                35,
                34,
                41,
                40,
                31,
                30,
                37,
                36,
                32,
                33,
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
                5,
                4,
                10,
                11,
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
                20,
                23,
                22
            ],
            [
                40,
                41,
                36,
                37,
                28,
                29,
                32,
                33,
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
                54,
                55,
                42,
                43,
                44,
                45,
                2,
                3,
                8,
                9,
                13,
                12,
                4,
                5,
                10,
                11,
                0,
                1,
                6,
                7,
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
                29,
                28,
                33,
                32,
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
                55,
                54,
                43,
                42,
                45,
                44,
                3,
                2,
                9,
                8,
                12,
                13,
                5,
                4,
                11,
                10,
                1,
                0,
                7,
                6,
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
                55,
                54,
                46,
                47,
                52,
                53,
                49,
                48,
                51,
                50,
                33,
                32,
                31,
                30,
                34,
                35,
                39,
                38,
                28,
                29,
                41,
                40,
                36,
                37,
                23,
                22,
                16,
                17,
                14,
                15,
                19,
                18,
                27,
                26,
                20,
                21,
                24,
                25,
                1,
                0,
                2,
                3,
                7,
                6,
                10,
                11,
                12,
                13,
                9,
                8,
                4,
                5
            ],
            [
                43,
                42,
                44,
                45,
                54,
                55,
                47,
                46,
                53,
                52,
                48,
                49,
                50,
                51,
                32,
                33,
                30,
                31,
                35,
                34,
                38,
                39,
                29,
                28,
                40,
                41,
                37,
                36,
                22,
                23,
                17,
                16,
                15,
                14,
                18,
                19,
                26,
                27,
                21,
                20,
                25,
                24,
                0,
                1,
                3,
                2,
                6,
                7,
                11,
                10,
                13,
                12,
                8,
                9,
                5,
                4
            ],
            [
                44,
                45,
                47,
                46,
                43,
                42,
                48,
                49,
                54,
                55,
                51,
                50,
                53,
                52,
                36,
                37,
                33,
                32,
                31,
                30,
                34,
                35,
                39,
                38,
                28,
                29,
                41,
                40,
                25,
                24,
                18,
                19,
                16,
                17,
                21,
                20,
                15,
                14,
                22,
                23,
                26,
                27,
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
                12,
                13,
                9,
                8
            ],
            [
                45,
                44,
                46,
                47,
                42,
                43,
                49,
                48,
                55,
                54,
                50,
                51,
                52,
                53,
                37,
                36,
                32,
                33,
                30,
                31,
                35,
                34,
                38,
                39,
                29,
                28,
                40,
                41,
                24,
                25,
                19,
                18,
                17,
                16,
                20,
                21,
                14,
                15,
                23,
                22,
                27,
                26,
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
                13,
                12,
                8,
                9
            ],
            [
                46,
                47,
                49,
                48,
                45,
                44,
                50,
                51,
                42,
                43,
                53,
                52,
                55,
                54,
                41,
                40,
                36,
                37,
                33,
                32,
                31,
                30,
                34,
                35,
                39,
                38,
                28,
                29,
                27,
                26,
                20,
                21,
                18,
                19,
                23,
                22,
                17,
                16,
                24,
                25,
                14,
                15,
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
                12,
                13
            ],
            [
                47,
                46,
                48,
                49,
                44,
                45,
                51,
                50,
                43,
                42,
                52,
                53,
                54,
                55,
                40,
                41,
                37,
                36,
                32,
                33,
                30,
                31,
                35,
                34,
                38,
                39,
                29,
                28,
                26,
                27,
                21,
                20,
                19,
                18,
                22,
                23,
                16,
                17,
                25,
                24,
                15,
                14,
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
                13,
                12
            ],
            [
                48,
                49,
                51,
                50,
                47,
                46,
                52,
                53,
                44,
                45,
                55,
                54,
                43,
                42,
                28,
                29,
                41,
                40,
                36,
                37,
                33,
                32,
                31,
                30,
                34,
                35,
                39,
                38,
                15,
                14,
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
                16,
                17,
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
            ],
            [
                49,
                48,
                50,
                51,
                46,
                47,
                53,
                52,
                45,
                44,
                54,
                55,
                42,
                43,
                29,
                28,
                40,
                41,
                37,
                36,
                32,
                33,
                30,
                31,
                35,
                34,
                38,
                39,
                14,
                15,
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
                17,
                16,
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
            ],
            [
                50,
                51,
                53,
                52,
                49,
                48,
                54,
                55,
                46,
                47,
                43,
                42,
                45,
                44,
                39,
                38,
                28,
                29,
                41,
                40,
                36,
                37,
                33,
                32,
                31,
                30,
                34,
                35,
                17,
                16,
                24,
                25,
                22,
                23,
                27,
                26,
                21,
                20,
                14,
                15,
                18,
                19,
                10,
                11,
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
            ],
            [
                51,
                50,
                52,
                53,
                48,
                49,
                55,
                54,
                47,
                46,
                42,
                43,
                44,
                45,
                38,
                39,
                29,
                28,
                40,
                41,
                37,
                36,
                32,
                33,
                30,
                31,
                35,
                34,
                16,
                17,
                25,
                24,
                23,
                22,
                26,
                27,
                20,
                21,
                15,
                14,
                19,
                18,
                11,
                10,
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
            ],
            [
                52,
                53,
                55,
                54,
                51,
                50,
                42,
                43,
                48,
                49,
                45,
                44,
                47,
                46,
                34,
                35,
                39,
                38,
                28,
                29,
                41,
                40,
                36,
                37,
                33,
                32,
                31,
                30,
                19,
                18,
                26,
                27,
                24,
                25,
                15,
                14,
                23,
                22,
                16,
                17,
                20,
                21,
                7,
                6,
                10,
                11,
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
            ],
            [
                53,
                52,
                54,
                55,
                50,
                51,
                43,
                42,
                49,
                48,
                44,
                45,
                46,
                47,
                35,
                34,
                38,
                39,
                29,
                28,
                40,
                41,
                37,
                36,
                32,
                33,
                30,
                31,
                18,
                19,
                27,
                26,
                25,
                24,
                14,
                15,
                22,
                23,
                17,
                16,
                21,
                20,
                6,
                7,
                11,
                10,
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
            ],
            [
                54,
                55,
                43,
                42,
                53,
                52,
                44,
                45,
                50,
                51,
                47,
                46,
                49,
                48,
                31,
                30,
                34,
                35,
                39,
                38,
                28,
                29,
                41,
                40,
                36,
                37,
                33,
                32,
                21,
                20,
                14,
                15,
                26,
                27,
                17,
                16,
                25,
                24,
                18,
                19,
                22,
                23,
                2,
                3,
                7,
                6,
                10,
                11,
                12,
                13,
                9,
                8,
                4,
                5,
                1,
                0
            ],
            [
                55,
                54,
                42,
                43,
                52,
                53,
                45,
                44,
                51,
                50,
                46,
                47,
                48,
                49,
                30,
                31,
                35,
                34,
                38,
                39,
                29,
                28,
                40,
                41,
                37,
                36,
                32,
                33,
                20,
                21,
                15,
                14,
                27,
                26,
                16,
                17,
                24,
                25,
                19,
                18,
                23,
                22,
                3,
                2,
                6,
                7,
                11,
                10,
                13,
                12,
                8,
                9,
                5,
                4,
                0,
                1
            ]
        ]
    },
    'fusion': {
        'identity': 'A1g',
        'irreps': [
            'A1g',
            'A2g',
            'E1g',
            'E2g',
            'E3g',
            'A1u',
            'A2u',
            'E1u',
            'E2u',
            'E3u',
            'E1hg',
            'E3hg',
            'E5hg',
            '1E7hg',
            '2E7hg',
            'E1hu',
            'E3hu',
            'E5hu',
            '1E7hu',
            '2E7hu'
        ],
        'kind': 'table',
        'n_irreps': 20,
        'products': [
            {
                'a': 'A1g',
                'b': 'E1hg',
                'diagonal': False,
                'display': 'E_1/2,g',
                'terms': [{'irrep': 'E1hg', 'mult': 1}]
            },
            {
                'a': 'A1g',
                'b': 'E3hg',
                'diagonal': False,
                'display': 'E_3/2,g',
                'terms': [{'irrep': 'E3hg', 'mult': 1}]
            },
            {
                'a': 'A1g',
                'b': 'E5hg',
                'diagonal': False,
                'display': 'E_5/2,g',
                'terms': [{'irrep': 'E5hg', 'mult': 1}]
            },
            {
                'a': 'A1g',
                'b': '1E7hg',
                'diagonal': False,
                'display': '1E_7/2,g',
                'terms': [{'irrep': '1E7hg', 'mult': 1}]
            },
            {
                'a': 'A1g',
                'b': '2E7hg',
                'diagonal': False,
                'display': '2E_7/2,g',
                'terms': [{'irrep': '2E7hg', 'mult': 1}]
            },
            {
                'a': 'A1g',
                'b': 'E1hu',
                'diagonal': False,
                'display': 'E_1/2,u',
                'terms': [{'irrep': 'E1hu', 'mult': 1}]
            },
            {
                'a': 'A1g',
                'b': 'E3hu',
                'diagonal': False,
                'display': 'E_3/2,u',
                'terms': [{'irrep': 'E3hu', 'mult': 1}]
            },
            {
                'a': 'A1g',
                'b': 'E5hu',
                'diagonal': False,
                'display': 'E_5/2,u',
                'terms': [{'irrep': 'E5hu', 'mult': 1}]
            },
            {
                'a': 'A1g',
                'b': '1E7hu',
                'diagonal': False,
                'display': '1E_7/2,u',
                'terms': [{'irrep': '1E7hu', 'mult': 1}]
            },
            {
                'a': 'A1g',
                'b': '2E7hu',
                'diagonal': False,
                'display': '2E_7/2,u',
                'terms': [{'irrep': '2E7hu', 'mult': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E1hg',
                'diagonal': False,
                'display': 'E_1/2,g',
                'terms': [{'irrep': 'E1hg', 'mult': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E3hg',
                'diagonal': False,
                'display': 'E_3/2,g',
                'terms': [{'irrep': 'E3hg', 'mult': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E5hg',
                'diagonal': False,
                'display': 'E_5/2,g',
                'terms': [{'irrep': 'E5hg', 'mult': 1}]
            },
            {
                'a': 'A2g',
                'b': '1E7hg',
                'diagonal': False,
                'display': '2E_7/2,g',
                'terms': [{'irrep': '2E7hg', 'mult': 1}]
            },
            {
                'a': 'A2g',
                'b': '2E7hg',
                'diagonal': False,
                'display': '1E_7/2,g',
                'terms': [{'irrep': '1E7hg', 'mult': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E1hu',
                'diagonal': False,
                'display': 'E_1/2,u',
                'terms': [{'irrep': 'E1hu', 'mult': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E3hu',
                'diagonal': False,
                'display': 'E_3/2,u',
                'terms': [{'irrep': 'E3hu', 'mult': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E5hu',
                'diagonal': False,
                'display': 'E_5/2,u',
                'terms': [{'irrep': 'E5hu', 'mult': 1}]
            },
            {
                'a': 'A2g',
                'b': '1E7hu',
                'diagonal': False,
                'display': '2E_7/2,u',
                'terms': [{'irrep': '2E7hu', 'mult': 1}]
            },
            {
                'a': 'A2g',
                'b': '2E7hu',
                'diagonal': False,
                'display': '1E_7/2,u',
                'terms': [{'irrep': '1E7hu', 'mult': 1}]
            },
            {
                'a': 'E1g',
                'b': 'E1hg',
                'diagonal': False,
                'display': 'E_1/2,g + E_3/2,g',
                'terms': [{'irrep': 'E1hg', 'mult': 1}, {'irrep': 'E3hg', 'mult': 1}]
            },
            {
                'a': 'E1g',
                'b': 'E3hg',
                'diagonal': False,
                'display': 'E_1/2,g + E_5/2,g',
                'terms': [{'irrep': 'E1hg', 'mult': 1}, {'irrep': 'E5hg', 'mult': 1}]
            },
            {
                'a': 'E1g',
                'b': 'E5hg',
                'diagonal': False,
                'display': 'E_3/2,g + 1E_7/2,g + 2E_7/2,g',
                'terms': [
                    {'irrep': 'E3hg', 'mult': 1},
                    {'irrep': '1E7hg', 'mult': 1},
                    {'irrep': '2E7hg', 'mult': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': '1E7hg',
                'diagonal': False,
                'display': 'E_5/2,g',
                'terms': [{'irrep': 'E5hg', 'mult': 1}]
            },
            {
                'a': 'E1g',
                'b': '2E7hg',
                'diagonal': False,
                'display': 'E_5/2,g',
                'terms': [{'irrep': 'E5hg', 'mult': 1}]
            },
            {
                'a': 'E1g',
                'b': 'E1hu',
                'diagonal': False,
                'display': 'E_1/2,u + E_3/2,u',
                'terms': [{'irrep': 'E1hu', 'mult': 1}, {'irrep': 'E3hu', 'mult': 1}]
            },
            {
                'a': 'E1g',
                'b': 'E3hu',
                'diagonal': False,
                'display': 'E_1/2,u + E_5/2,u',
                'terms': [{'irrep': 'E1hu', 'mult': 1}, {'irrep': 'E5hu', 'mult': 1}]
            },
            {
                'a': 'E1g',
                'b': 'E5hu',
                'diagonal': False,
                'display': 'E_3/2,u + 1E_7/2,u + 2E_7/2,u',
                'terms': [
                    {'irrep': 'E3hu', 'mult': 1},
                    {'irrep': '1E7hu', 'mult': 1},
                    {'irrep': '2E7hu', 'mult': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': '1E7hu',
                'diagonal': False,
                'display': 'E_5/2,u',
                'terms': [{'irrep': 'E5hu', 'mult': 1}]
            },
            {
                'a': 'E1g',
                'b': '2E7hu',
                'diagonal': False,
                'display': 'E_5/2,u',
                'terms': [{'irrep': 'E5hu', 'mult': 1}]
            },
            {
                'a': 'E2g',
                'b': 'E1hg',
                'diagonal': False,
                'display': 'E_3/2,g + E_5/2,g',
                'terms': [{'irrep': 'E3hg', 'mult': 1}, {'irrep': 'E5hg', 'mult': 1}]
            },
            {
                'a': 'E2g',
                'b': 'E3hg',
                'diagonal': False,
                'display': 'E_1/2,g + 1E_7/2,g + 2E_7/2,g',
                'terms': [
                    {'irrep': 'E1hg', 'mult': 1},
                    {'irrep': '1E7hg', 'mult': 1},
                    {'irrep': '2E7hg', 'mult': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E5hg',
                'diagonal': False,
                'display': 'E_1/2,g + E_5/2,g',
                'terms': [{'irrep': 'E1hg', 'mult': 1}, {'irrep': 'E5hg', 'mult': 1}]
            },
            {
                'a': 'E2g',
                'b': '1E7hg',
                'diagonal': False,
                'display': 'E_3/2,g',
                'terms': [{'irrep': 'E3hg', 'mult': 1}]
            },
            {
                'a': 'E2g',
                'b': '2E7hg',
                'diagonal': False,
                'display': 'E_3/2,g',
                'terms': [{'irrep': 'E3hg', 'mult': 1}]
            },
            {
                'a': 'E2g',
                'b': 'E1hu',
                'diagonal': False,
                'display': 'E_3/2,u + E_5/2,u',
                'terms': [{'irrep': 'E3hu', 'mult': 1}, {'irrep': 'E5hu', 'mult': 1}]
            },
            {
                'a': 'E2g',
                'b': 'E3hu',
                'diagonal': False,
                'display': 'E_1/2,u + 1E_7/2,u + 2E_7/2,u',
                'terms': [
                    {'irrep': 'E1hu', 'mult': 1},
                    {'irrep': '1E7hu', 'mult': 1},
                    {'irrep': '2E7hu', 'mult': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E5hu',
                'diagonal': False,
                'display': 'E_1/2,u + E_5/2,u',
                'terms': [{'irrep': 'E1hu', 'mult': 1}, {'irrep': 'E5hu', 'mult': 1}]
            },
            {
                'a': 'E2g',
                'b': '1E7hu',
                'diagonal': False,
                'display': 'E_3/2,u',
                'terms': [{'irrep': 'E3hu', 'mult': 1}]
            },
            {
                'a': 'E2g',
                'b': '2E7hu',
                'diagonal': False,
                'display': 'E_3/2,u',
                'terms': [{'irrep': 'E3hu', 'mult': 1}]
            },
            {
                'a': 'E3g',
                'b': 'E1hg',
                'diagonal': False,
                'display': 'E_5/2,g + 1E_7/2,g + 2E_7/2,g',
                'terms': [
                    {'irrep': 'E5hg', 'mult': 1},
                    {'irrep': '1E7hg', 'mult': 1},
                    {'irrep': '2E7hg', 'mult': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E3hg',
                'diagonal': False,
                'display': 'E_3/2,g + E_5/2,g',
                'terms': [{'irrep': 'E3hg', 'mult': 1}, {'irrep': 'E5hg', 'mult': 1}]
            },
            {
                'a': 'E3g',
                'b': 'E5hg',
                'diagonal': False,
                'display': 'E_1/2,g + E_3/2,g',
                'terms': [{'irrep': 'E1hg', 'mult': 1}, {'irrep': 'E3hg', 'mult': 1}]
            },
            {
                'a': 'E3g',
                'b': '1E7hg',
                'diagonal': False,
                'display': 'E_1/2,g',
                'terms': [{'irrep': 'E1hg', 'mult': 1}]
            },
            {
                'a': 'E3g',
                'b': '2E7hg',
                'diagonal': False,
                'display': 'E_1/2,g',
                'terms': [{'irrep': 'E1hg', 'mult': 1}]
            },
            {
                'a': 'E3g',
                'b': 'E1hu',
                'diagonal': False,
                'display': 'E_5/2,u + 1E_7/2,u + 2E_7/2,u',
                'terms': [
                    {'irrep': 'E5hu', 'mult': 1},
                    {'irrep': '1E7hu', 'mult': 1},
                    {'irrep': '2E7hu', 'mult': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E3hu',
                'diagonal': False,
                'display': 'E_3/2,u + E_5/2,u',
                'terms': [{'irrep': 'E3hu', 'mult': 1}, {'irrep': 'E5hu', 'mult': 1}]
            },
            {
                'a': 'E3g',
                'b': 'E5hu',
                'diagonal': False,
                'display': 'E_1/2,u + E_3/2,u',
                'terms': [{'irrep': 'E1hu', 'mult': 1}, {'irrep': 'E3hu', 'mult': 1}]
            },
            {
                'a': 'E3g',
                'b': '1E7hu',
                'diagonal': False,
                'display': 'E_1/2,u',
                'terms': [{'irrep': 'E1hu', 'mult': 1}]
            },
            {
                'a': 'E3g',
                'b': '2E7hu',
                'diagonal': False,
                'display': 'E_1/2,u',
                'terms': [{'irrep': 'E1hu', 'mult': 1}]
            },
            {
                'a': 'A1u',
                'b': 'E1hg',
                'diagonal': False,
                'display': 'E_1/2,u',
                'terms': [{'irrep': 'E1hu', 'mult': 1}]
            },
            {
                'a': 'A1u',
                'b': 'E3hg',
                'diagonal': False,
                'display': 'E_3/2,u',
                'terms': [{'irrep': 'E3hu', 'mult': 1}]
            },
            {
                'a': 'A1u',
                'b': 'E5hg',
                'diagonal': False,
                'display': 'E_5/2,u',
                'terms': [{'irrep': 'E5hu', 'mult': 1}]
            },
            {
                'a': 'A1u',
                'b': '1E7hg',
                'diagonal': False,
                'display': '1E_7/2,u',
                'terms': [{'irrep': '1E7hu', 'mult': 1}]
            },
            {
                'a': 'A1u',
                'b': '2E7hg',
                'diagonal': False,
                'display': '2E_7/2,u',
                'terms': [{'irrep': '2E7hu', 'mult': 1}]
            },
            {
                'a': 'A1u',
                'b': 'E1hu',
                'diagonal': False,
                'display': 'E_1/2,g',
                'terms': [{'irrep': 'E1hg', 'mult': 1}]
            },
            {
                'a': 'A1u',
                'b': 'E3hu',
                'diagonal': False,
                'display': 'E_3/2,g',
                'terms': [{'irrep': 'E3hg', 'mult': 1}]
            },
            {
                'a': 'A1u',
                'b': 'E5hu',
                'diagonal': False,
                'display': 'E_5/2,g',
                'terms': [{'irrep': 'E5hg', 'mult': 1}]
            },
            {
                'a': 'A1u',
                'b': '1E7hu',
                'diagonal': False,
                'display': '1E_7/2,g',
                'terms': [{'irrep': '1E7hg', 'mult': 1}]
            },
            {
                'a': 'A1u',
                'b': '2E7hu',
                'diagonal': False,
                'display': '2E_7/2,g',
                'terms': [{'irrep': '2E7hg', 'mult': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E1hg',
                'diagonal': False,
                'display': 'E_1/2,u',
                'terms': [{'irrep': 'E1hu', 'mult': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E3hg',
                'diagonal': False,
                'display': 'E_3/2,u',
                'terms': [{'irrep': 'E3hu', 'mult': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E5hg',
                'diagonal': False,
                'display': 'E_5/2,u',
                'terms': [{'irrep': 'E5hu', 'mult': 1}]
            },
            {
                'a': 'A2u',
                'b': '1E7hg',
                'diagonal': False,
                'display': '2E_7/2,u',
                'terms': [{'irrep': '2E7hu', 'mult': 1}]
            },
            {
                'a': 'A2u',
                'b': '2E7hg',
                'diagonal': False,
                'display': '1E_7/2,u',
                'terms': [{'irrep': '1E7hu', 'mult': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E1hu',
                'diagonal': False,
                'display': 'E_1/2,g',
                'terms': [{'irrep': 'E1hg', 'mult': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E3hu',
                'diagonal': False,
                'display': 'E_3/2,g',
                'terms': [{'irrep': 'E3hg', 'mult': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E5hu',
                'diagonal': False,
                'display': 'E_5/2,g',
                'terms': [{'irrep': 'E5hg', 'mult': 1}]
            },
            {
                'a': 'A2u',
                'b': '1E7hu',
                'diagonal': False,
                'display': '2E_7/2,g',
                'terms': [{'irrep': '2E7hg', 'mult': 1}]
            },
            {
                'a': 'A2u',
                'b': '2E7hu',
                'diagonal': False,
                'display': '1E_7/2,g',
                'terms': [{'irrep': '1E7hg', 'mult': 1}]
            },
            {
                'a': 'E1u',
                'b': 'E1hg',
                'diagonal': False,
                'display': 'E_1/2,u + E_3/2,u',
                'terms': [{'irrep': 'E1hu', 'mult': 1}, {'irrep': 'E3hu', 'mult': 1}]
            },
            {
                'a': 'E1u',
                'b': 'E3hg',
                'diagonal': False,
                'display': 'E_1/2,u + E_5/2,u',
                'terms': [{'irrep': 'E1hu', 'mult': 1}, {'irrep': 'E5hu', 'mult': 1}]
            },
            {
                'a': 'E1u',
                'b': 'E5hg',
                'diagonal': False,
                'display': 'E_3/2,u + 1E_7/2,u + 2E_7/2,u',
                'terms': [
                    {'irrep': 'E3hu', 'mult': 1},
                    {'irrep': '1E7hu', 'mult': 1},
                    {'irrep': '2E7hu', 'mult': 1}
                ]
            },
            {
                'a': 'E1u',
                'b': '1E7hg',
                'diagonal': False,
                'display': 'E_5/2,u',
                'terms': [{'irrep': 'E5hu', 'mult': 1}]
            },
            {
                'a': 'E1u',
                'b': '2E7hg',
                'diagonal': False,
                'display': 'E_5/2,u',
                'terms': [{'irrep': 'E5hu', 'mult': 1}]
            },
            {
                'a': 'E1u',
                'b': 'E1hu',
                'diagonal': False,
                'display': 'E_1/2,g + E_3/2,g',
                'terms': [{'irrep': 'E1hg', 'mult': 1}, {'irrep': 'E3hg', 'mult': 1}]
            },
            {
                'a': 'E1u',
                'b': 'E3hu',
                'diagonal': False,
                'display': 'E_1/2,g + E_5/2,g',
                'terms': [{'irrep': 'E1hg', 'mult': 1}, {'irrep': 'E5hg', 'mult': 1}]
            },
            {
                'a': 'E1u',
                'b': 'E5hu',
                'diagonal': False,
                'display': 'E_3/2,g + 1E_7/2,g + 2E_7/2,g',
                'terms': [
                    {'irrep': 'E3hg', 'mult': 1},
                    {'irrep': '1E7hg', 'mult': 1},
                    {'irrep': '2E7hg', 'mult': 1}
                ]
            },
            {
                'a': 'E1u',
                'b': '1E7hu',
                'diagonal': False,
                'display': 'E_5/2,g',
                'terms': [{'irrep': 'E5hg', 'mult': 1}]
            },
            {
                'a': 'E1u',
                'b': '2E7hu',
                'diagonal': False,
                'display': 'E_5/2,g',
                'terms': [{'irrep': 'E5hg', 'mult': 1}]
            },
            {
                'a': 'E2u',
                'b': 'E1hg',
                'diagonal': False,
                'display': 'E_3/2,u + E_5/2,u',
                'terms': [{'irrep': 'E3hu', 'mult': 1}, {'irrep': 'E5hu', 'mult': 1}]
            },
            {
                'a': 'E2u',
                'b': 'E3hg',
                'diagonal': False,
                'display': 'E_1/2,u + 1E_7/2,u + 2E_7/2,u',
                'terms': [
                    {'irrep': 'E1hu', 'mult': 1},
                    {'irrep': '1E7hu', 'mult': 1},
                    {'irrep': '2E7hu', 'mult': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E5hg',
                'diagonal': False,
                'display': 'E_1/2,u + E_5/2,u',
                'terms': [{'irrep': 'E1hu', 'mult': 1}, {'irrep': 'E5hu', 'mult': 1}]
            },
            {
                'a': 'E2u',
                'b': '1E7hg',
                'diagonal': False,
                'display': 'E_3/2,u',
                'terms': [{'irrep': 'E3hu', 'mult': 1}]
            },
            {
                'a': 'E2u',
                'b': '2E7hg',
                'diagonal': False,
                'display': 'E_3/2,u',
                'terms': [{'irrep': 'E3hu', 'mult': 1}]
            },
            {
                'a': 'E2u',
                'b': 'E1hu',
                'diagonal': False,
                'display': 'E_3/2,g + E_5/2,g',
                'terms': [{'irrep': 'E3hg', 'mult': 1}, {'irrep': 'E5hg', 'mult': 1}]
            },
            {
                'a': 'E2u',
                'b': 'E3hu',
                'diagonal': False,
                'display': 'E_1/2,g + 1E_7/2,g + 2E_7/2,g',
                'terms': [
                    {'irrep': 'E1hg', 'mult': 1},
                    {'irrep': '1E7hg', 'mult': 1},
                    {'irrep': '2E7hg', 'mult': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E5hu',
                'diagonal': False,
                'display': 'E_1/2,g + E_5/2,g',
                'terms': [{'irrep': 'E1hg', 'mult': 1}, {'irrep': 'E5hg', 'mult': 1}]
            },
            {
                'a': 'E2u',
                'b': '1E7hu',
                'diagonal': False,
                'display': 'E_3/2,g',
                'terms': [{'irrep': 'E3hg', 'mult': 1}]
            },
            {
                'a': 'E2u',
                'b': '2E7hu',
                'diagonal': False,
                'display': 'E_3/2,g',
                'terms': [{'irrep': 'E3hg', 'mult': 1}]
            },
            {
                'a': 'E3u',
                'b': 'E1hg',
                'diagonal': False,
                'display': 'E_5/2,u + 1E_7/2,u + 2E_7/2,u',
                'terms': [
                    {'irrep': 'E5hu', 'mult': 1},
                    {'irrep': '1E7hu', 'mult': 1},
                    {'irrep': '2E7hu', 'mult': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E3hg',
                'diagonal': False,
                'display': 'E_3/2,u + E_5/2,u',
                'terms': [{'irrep': 'E3hu', 'mult': 1}, {'irrep': 'E5hu', 'mult': 1}]
            },
            {
                'a': 'E3u',
                'b': 'E5hg',
                'diagonal': False,
                'display': 'E_1/2,u + E_3/2,u',
                'terms': [{'irrep': 'E1hu', 'mult': 1}, {'irrep': 'E3hu', 'mult': 1}]
            },
            {
                'a': 'E3u',
                'b': '1E7hg',
                'diagonal': False,
                'display': 'E_1/2,u',
                'terms': [{'irrep': 'E1hu', 'mult': 1}]
            },
            {
                'a': 'E3u',
                'b': '2E7hg',
                'diagonal': False,
                'display': 'E_1/2,u',
                'terms': [{'irrep': 'E1hu', 'mult': 1}]
            },
            {
                'a': 'E3u',
                'b': 'E1hu',
                'diagonal': False,
                'display': 'E_5/2,g + 1E_7/2,g + 2E_7/2,g',
                'terms': [
                    {'irrep': 'E5hg', 'mult': 1},
                    {'irrep': '1E7hg', 'mult': 1},
                    {'irrep': '2E7hg', 'mult': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E3hu',
                'diagonal': False,
                'display': 'E_3/2,g + E_5/2,g',
                'terms': [{'irrep': 'E3hg', 'mult': 1}, {'irrep': 'E5hg', 'mult': 1}]
            },
            {
                'a': 'E3u',
                'b': 'E5hu',
                'diagonal': False,
                'display': 'E_1/2,g + E_3/2,g',
                'terms': [{'irrep': 'E1hg', 'mult': 1}, {'irrep': 'E3hg', 'mult': 1}]
            },
            {
                'a': 'E3u',
                'b': '1E7hu',
                'diagonal': False,
                'display': 'E_1/2,g',
                'terms': [{'irrep': 'E1hg', 'mult': 1}]
            },
            {
                'a': 'E3u',
                'b': '2E7hu',
                'diagonal': False,
                'display': 'E_1/2,g',
                'terms': [{'irrep': 'E1hg', 'mult': 1}]
            },
            {
                'a': 'E1hg',
                'antisymmetric': [{'irrep': 'A1g', 'mult': 1}],
                'b': 'E1hg',
                'diagonal': True,
                'display': '{A_1g} + A_2g + E_1g',
                'symmetric': [{'irrep': 'A2g', 'mult': 1}, {'irrep': 'E1g', 'mult': 1}],
                'terms': [
                    {'irrep': 'A1g', 'mult': 1},
                    {'irrep': 'A2g', 'mult': 1},
                    {'irrep': 'E1g', 'mult': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E3hg',
                'diagonal': False,
                'display': 'E_1g + E_2g',
                'terms': [{'irrep': 'E1g', 'mult': 1}, {'irrep': 'E2g', 'mult': 1}]
            },
            {
                'a': 'E1hg',
                'b': 'E5hg',
                'diagonal': False,
                'display': 'E_2g + E_3g',
                'terms': [{'irrep': 'E2g', 'mult': 1}, {'irrep': 'E3g', 'mult': 1}]
            },
            {
                'a': 'E1hg',
                'b': '1E7hg',
                'diagonal': False,
                'display': 'E_3g',
                'terms': [{'irrep': 'E3g', 'mult': 1}]
            },
            {
                'a': 'E1hg',
                'b': '2E7hg',
                'diagonal': False,
                'display': 'E_3g',
                'terms': [{'irrep': 'E3g', 'mult': 1}]
            },
            {
                'a': 'E1hg',
                'b': 'E1hu',
                'diagonal': False,
                'display': 'A_1u + A_2u + E_1u',
                'terms': [
                    {'irrep': 'A1u', 'mult': 1},
                    {'irrep': 'A2u', 'mult': 1},
                    {'irrep': 'E1u', 'mult': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E3hu',
                'diagonal': False,
                'display': 'E_1u + E_2u',
                'terms': [{'irrep': 'E1u', 'mult': 1}, {'irrep': 'E2u', 'mult': 1}]
            },
            {
                'a': 'E1hg',
                'b': 'E5hu',
                'diagonal': False,
                'display': 'E_2u + E_3u',
                'terms': [{'irrep': 'E2u', 'mult': 1}, {'irrep': 'E3u', 'mult': 1}]
            },
            {
                'a': 'E1hg',
                'b': '1E7hu',
                'diagonal': False,
                'display': 'E_3u',
                'terms': [{'irrep': 'E3u', 'mult': 1}]
            },
            {
                'a': 'E1hg',
                'b': '2E7hu',
                'diagonal': False,
                'display': 'E_3u',
                'terms': [{'irrep': 'E3u', 'mult': 1}]
            },
            {
                'a': 'E3hg',
                'antisymmetric': [{'irrep': 'A1g', 'mult': 1}],
                'b': 'E3hg',
                'diagonal': True,
                'display': '{A_1g} + A_2g + E_3g',
                'symmetric': [{'irrep': 'A2g', 'mult': 1}, {'irrep': 'E3g', 'mult': 1}],
                'terms': [
                    {'irrep': 'A1g', 'mult': 1},
                    {'irrep': 'A2g', 'mult': 1},
                    {'irrep': 'E3g', 'mult': 1}
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E5hg',
                'diagonal': False,
                'display': 'E_1g + E_3g',
                'terms': [{'irrep': 'E1g', 'mult': 1}, {'irrep': 'E3g', 'mult': 1}]
            },
            {
                'a': 'E3hg',
                'b': '1E7hg',
                'diagonal': False,
                'display': 'E_2g',
                'terms': [{'irrep': 'E2g', 'mult': 1}]
            },
            {
                'a': 'E3hg',
                'b': '2E7hg',
                'diagonal': False,
                'display': 'E_2g',
                'terms': [{'irrep': 'E2g', 'mult': 1}]
            },
            {
                'a': 'E3hg',
                'b': 'E1hu',
                'diagonal': False,
                'display': 'E_1u + E_2u',
                'terms': [{'irrep': 'E1u', 'mult': 1}, {'irrep': 'E2u', 'mult': 1}]
            },
            {
                'a': 'E3hg',
                'b': 'E3hu',
                'diagonal': False,
                'display': 'A_1u + A_2u + E_3u',
                'terms': [
                    {'irrep': 'A1u', 'mult': 1},
                    {'irrep': 'A2u', 'mult': 1},
                    {'irrep': 'E3u', 'mult': 1}
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E5hu',
                'diagonal': False,
                'display': 'E_1u + E_3u',
                'terms': [{'irrep': 'E1u', 'mult': 1}, {'irrep': 'E3u', 'mult': 1}]
            },
            {
                'a': 'E3hg',
                'b': '1E7hu',
                'diagonal': False,
                'display': 'E_2u',
                'terms': [{'irrep': 'E2u', 'mult': 1}]
            },
            {
                'a': 'E3hg',
                'b': '2E7hu',
                'diagonal': False,
                'display': 'E_2u',
                'terms': [{'irrep': 'E2u', 'mult': 1}]
            },
            {
                'a': 'E5hg',
                'antisymmetric': [{'irrep': 'A1g', 'mult': 1}],
                'b': 'E5hg',
                'diagonal': True,
                'display': '{A_1g} + A_2g + E_2g',
                'symmetric': [{'irrep': 'A2g', 'mult': 1}, {'irrep': 'E2g', 'mult': 1}],
                'terms': [
                    {'irrep': 'A1g', 'mult': 1},
                    {'irrep': 'A2g', 'mult': 1},
                    {'irrep': 'E2g', 'mult': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': '1E7hg',
                'diagonal': False,
                'display': 'E_1g',
                'terms': [{'irrep': 'E1g', 'mult': 1}]
            },
            {
                'a': 'E5hg',
                'b': '2E7hg',
                'diagonal': False,
                'display': 'E_1g',
                'terms': [{'irrep': 'E1g', 'mult': 1}]
            },
            {
                'a': 'E5hg',
                'b': 'E1hu',
                'diagonal': False,
                'display': 'E_2u + E_3u',
                'terms': [{'irrep': 'E2u', 'mult': 1}, {'irrep': 'E3u', 'mult': 1}]
            },
            {
                'a': 'E5hg',
                'b': 'E3hu',
                'diagonal': False,
                'display': 'E_1u + E_3u',
                'terms': [{'irrep': 'E1u', 'mult': 1}, {'irrep': 'E3u', 'mult': 1}]
            },
            {
                'a': 'E5hg',
                'b': 'E5hu',
                'diagonal': False,
                'display': 'A_1u + A_2u + E_2u',
                'terms': [
                    {'irrep': 'A1u', 'mult': 1},
                    {'irrep': 'A2u', 'mult': 1},
                    {'irrep': 'E2u', 'mult': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': '1E7hu',
                'diagonal': False,
                'display': 'E_1u',
                'terms': [{'irrep': 'E1u', 'mult': 1}]
            },
            {
                'a': 'E5hg',
                'b': '2E7hu',
                'diagonal': False,
                'display': 'E_1u',
                'terms': [{'irrep': 'E1u', 'mult': 1}]
            },
            {
                'a': '1E7hg',
                'antisymmetric': [],
                'b': '1E7hg',
                'diagonal': True,
                'display': 'A_2g',
                'symmetric': [{'irrep': 'A2g', 'mult': 1}],
                'terms': [{'irrep': 'A2g', 'mult': 1}]
            },
            {
                'a': '1E7hg',
                'b': '2E7hg',
                'diagonal': False,
                'display': 'A_1g',
                'terms': [{'irrep': 'A1g', 'mult': 1}]
            },
            {
                'a': '1E7hg',
                'b': 'E1hu',
                'diagonal': False,
                'display': 'E_3u',
                'terms': [{'irrep': 'E3u', 'mult': 1}]
            },
            {
                'a': '1E7hg',
                'b': 'E3hu',
                'diagonal': False,
                'display': 'E_2u',
                'terms': [{'irrep': 'E2u', 'mult': 1}]
            },
            {
                'a': '1E7hg',
                'b': 'E5hu',
                'diagonal': False,
                'display': 'E_1u',
                'terms': [{'irrep': 'E1u', 'mult': 1}]
            },
            {
                'a': '1E7hg',
                'b': '1E7hu',
                'diagonal': False,
                'display': 'A_2u',
                'terms': [{'irrep': 'A2u', 'mult': 1}]
            },
            {
                'a': '1E7hg',
                'b': '2E7hu',
                'diagonal': False,
                'display': 'A_1u',
                'terms': [{'irrep': 'A1u', 'mult': 1}]
            },
            {
                'a': '2E7hg',
                'antisymmetric': [],
                'b': '2E7hg',
                'diagonal': True,
                'display': 'A_2g',
                'symmetric': [{'irrep': 'A2g', 'mult': 1}],
                'terms': [{'irrep': 'A2g', 'mult': 1}]
            },
            {
                'a': '2E7hg',
                'b': 'E1hu',
                'diagonal': False,
                'display': 'E_3u',
                'terms': [{'irrep': 'E3u', 'mult': 1}]
            },
            {
                'a': '2E7hg',
                'b': 'E3hu',
                'diagonal': False,
                'display': 'E_2u',
                'terms': [{'irrep': 'E2u', 'mult': 1}]
            },
            {
                'a': '2E7hg',
                'b': 'E5hu',
                'diagonal': False,
                'display': 'E_1u',
                'terms': [{'irrep': 'E1u', 'mult': 1}]
            },
            {
                'a': '2E7hg',
                'b': '1E7hu',
                'diagonal': False,
                'display': 'A_1u',
                'terms': [{'irrep': 'A1u', 'mult': 1}]
            },
            {
                'a': '2E7hg',
                'b': '2E7hu',
                'diagonal': False,
                'display': 'A_2u',
                'terms': [{'irrep': 'A2u', 'mult': 1}]
            },
            {
                'a': 'E1hu',
                'antisymmetric': [{'irrep': 'A1g', 'mult': 1}],
                'b': 'E1hu',
                'diagonal': True,
                'display': '{A_1g} + A_2g + E_1g',
                'symmetric': [{'irrep': 'A2g', 'mult': 1}, {'irrep': 'E1g', 'mult': 1}],
                'terms': [
                    {'irrep': 'A1g', 'mult': 1},
                    {'irrep': 'A2g', 'mult': 1},
                    {'irrep': 'E1g', 'mult': 1}
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E3hu',
                'diagonal': False,
                'display': 'E_1g + E_2g',
                'terms': [{'irrep': 'E1g', 'mult': 1}, {'irrep': 'E2g', 'mult': 1}]
            },
            {
                'a': 'E1hu',
                'b': 'E5hu',
                'diagonal': False,
                'display': 'E_2g + E_3g',
                'terms': [{'irrep': 'E2g', 'mult': 1}, {'irrep': 'E3g', 'mult': 1}]
            },
            {
                'a': 'E1hu',
                'b': '1E7hu',
                'diagonal': False,
                'display': 'E_3g',
                'terms': [{'irrep': 'E3g', 'mult': 1}]
            },
            {
                'a': 'E1hu',
                'b': '2E7hu',
                'diagonal': False,
                'display': 'E_3g',
                'terms': [{'irrep': 'E3g', 'mult': 1}]
            },
            {
                'a': 'E3hu',
                'antisymmetric': [{'irrep': 'A1g', 'mult': 1}],
                'b': 'E3hu',
                'diagonal': True,
                'display': '{A_1g} + A_2g + E_3g',
                'symmetric': [{'irrep': 'A2g', 'mult': 1}, {'irrep': 'E3g', 'mult': 1}],
                'terms': [
                    {'irrep': 'A1g', 'mult': 1},
                    {'irrep': 'A2g', 'mult': 1},
                    {'irrep': 'E3g', 'mult': 1}
                ]
            },
            {
                'a': 'E3hu',
                'b': 'E5hu',
                'diagonal': False,
                'display': 'E_1g + E_3g',
                'terms': [{'irrep': 'E1g', 'mult': 1}, {'irrep': 'E3g', 'mult': 1}]
            },
            {
                'a': 'E3hu',
                'b': '1E7hu',
                'diagonal': False,
                'display': 'E_2g',
                'terms': [{'irrep': 'E2g', 'mult': 1}]
            },
            {
                'a': 'E3hu',
                'b': '2E7hu',
                'diagonal': False,
                'display': 'E_2g',
                'terms': [{'irrep': 'E2g', 'mult': 1}]
            },
            {
                'a': 'E5hu',
                'antisymmetric': [{'irrep': 'A1g', 'mult': 1}],
                'b': 'E5hu',
                'diagonal': True,
                'display': '{A_1g} + A_2g + E_2g',
                'symmetric': [{'irrep': 'A2g', 'mult': 1}, {'irrep': 'E2g', 'mult': 1}],
                'terms': [
                    {'irrep': 'A1g', 'mult': 1},
                    {'irrep': 'A2g', 'mult': 1},
                    {'irrep': 'E2g', 'mult': 1}
                ]
            },
            {
                'a': 'E5hu',
                'b': '1E7hu',
                'diagonal': False,
                'display': 'E_1g',
                'terms': [{'irrep': 'E1g', 'mult': 1}]
            },
            {
                'a': 'E5hu',
                'b': '2E7hu',
                'diagonal': False,
                'display': 'E_1g',
                'terms': [{'irrep': 'E1g', 'mult': 1}]
            },
            {
                'a': '1E7hu',
                'antisymmetric': [],
                'b': '1E7hu',
                'diagonal': True,
                'display': 'A_2g',
                'symmetric': [{'irrep': 'A2g', 'mult': 1}],
                'terms': [{'irrep': 'A2g', 'mult': 1}]
            },
            {
                'a': '1E7hu',
                'b': '2E7hu',
                'diagonal': False,
                'display': 'A_1g',
                'terms': [{'irrep': 'A1g', 'mult': 1}]
            },
            {
                'a': '2E7hu',
                'antisymmetric': [],
                'b': '2E7hu',
                'diagonal': True,
                'display': 'A_2g',
                'symmetric': [{'irrep': 'A2g', 'mult': 1}],
                'terms': [{'irrep': 'A2g', 'mult': 1}]
            }
        ],
        'vector_products': 'rotation/D7d#/fusion/products'
    },
    'group': {
        'abstract_type': 'Z_2 x (Z_7 : Z_4)',
        'alternative_names': [],
        'altmann_T': 46,
        'automorphisms': {
            'class_orbits': [
                ['E'],
                ['bE'],
                ['C7', 'bC72', 'C73'],
                ['bC7', 'C72', 'bC73'],
                ['C2', 'bC2', 'sd', 'bsd'],
                ['i', 'bi'],
                ['S14', 'bS14', 'S143', 'bS143', 'S145', 'bS145']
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
                ['C2', 'bC2'],
                ['i'],
                ['bi'],
                ['S14'],
                ['bS14'],
                ['S143'],
                ['bS143'],
                ['S145'],
                ['bS145'],
                ['sd', 'bsd']
            ],
            'induced_irrep_orbits': [
                ['A1g'],
                ['A2g'],
                ['E1g'],
                ['E2g'],
                ['E3g'],
                ['A1u'],
                ['A2u'],
                ['E1u'],
                ['E2u'],
                ['E3u'],
                ['E1hg'],
                ['E3hg'],
                ['E5hg'],
                ['1E7hg', '2E7hg'],
                ['E1hu'],
                ['E3hu'],
                ['E5hu'],
                ['1E7hu', '2E7hu']
            ],
            'induced_order': 28,
            'inner_order': 14,
            'irrep_orbits': [
                ['A1g'],
                ['A2g'],
                ['E1g', 'E2g', 'E3g'],
                ['A1u', 'A2u'],
                ['E1u', 'E2u', 'E3u'],
                ['E1hg', 'E3hg', 'E5hg', 'E1hu', 'E3hu', 'E5hu'],
                ['1E7hg', '2E7hg', '1E7hu', '2E7hu']
            ],
            'order': 336,
            'outer_order': 24
        },
        'center': {'double_class': '2S2', 'index': 14, 'node': 'n05', 'order': 4, 'symbol': '2C_i'},
        'centralizer': {'normalizer_index': 28, 'symbol': '2C_i'},
        'commutator_subgroup': {'double_class': 'C7', 'index': 8, 'node': 'n07', 'order': 7, 'symbol': 'C_7'},
        'conway_smith': {'reason': 'not-in-source', 'value': None},
        'cover_of': 'rotation/D7d#',
        'gap_smallgroup_id': [56, 6],
        'hermann_mauguin': '^d-7m',
        'hk': {'reason': 'not-defined-for-family', 'value': None},
        'normalizer': {'index': 2, 'symbol': '2D_14h'},
        'order': 56,
        'product_form': {
            'count': {'direct': 4, 'semidirect': 5},
            'decomposable': True,
            'direct': [
                {
                    'H': {
                        'class_ids': ['C2', 'C7', 'C72', 'C73', 'E', 'bC2', 'bC7', 'bC72', 'bC73', 'bE'],
                        'class_size': 1,
                        'double_class': '2D7',
                        'node': 'n12',
                        'order': 28,
                        'symbol': '2D_7'
                    },
                    'K': {
                        'class_ids': ['E', 'i'],
                        'class_size': 1,
                        'double_class': 'S2',
                        'node': 'n02',
                        'order': 2,
                        'symbol': 'C_i'
                    },
                    'symbol': '2D_7 x C_i'
                },
                {
                    'H': {
                        'class_ids': ['C2', 'C7', 'C72', 'C73', 'E', 'bC2', 'bC7', 'bC72', 'bC73', 'bE'],
                        'class_size': 1,
                        'double_class': '2D7',
                        'node': 'n12',
                        'order': 28,
                        'symbol': '2D_7'
                    },
                    'K': {
                        'class_ids': ['E', 'bi'],
                        'class_size': 1,
                        'double_class': 'S2b',
                        'node': 'n03',
                        'order': 2,
                        'symbol': 'C_ib'
                    },
                    'symbol': '2D_7 x C_ib'
                },
                {
                    'H': {
                        'class_ids': ['C7', 'C72', 'C73', 'E', 'bC7', 'bC72', 'bC73', 'bE', 'bsd', 'sd'],
                        'class_size': 1,
                        'double_class': '2C7v',
                        'node': 'n14',
                        'order': 28,
                        'symbol': '2C_7v'
                    },
                    'K': {
                        'class_ids': ['E', 'i'],
                        'class_size': 1,
                        'double_class': 'S2',
                        'node': 'n02',
                        'order': 2,
                        'symbol': 'C_i'
                    },
                    'symbol': '2C_7v x C_i'
                },
                {
                    'H': {
                        'class_ids': ['C7', 'C72', 'C73', 'E', 'bC7', 'bC72', 'bC73', 'bE', 'bsd', 'sd'],
                        'class_size': 1,
                        'double_class': '2C7v',
                        'node': 'n14',
                        'order': 28,
                        'symbol': '2C_7v'
                    },
                    'K': {
                        'class_ids': ['E', 'bi'],
                        'class_size': 1,
                        'double_class': 'S2b',
                        'node': 'n03',
                        'order': 2,
                        'symbol': 'C_ib'
                    },
                    'symbol': '2C_7v x C_ib'
                }
            ],
            'semidirect': [
                {
                    'H': {
                        'class_ids': ['C72', 'E', 'S143', 'bC7', 'bC73', 'bS14', 'bS145', 'i'],
                        'class_size': 1,
                        'double_class': 'S14',
                        'node': 'n10',
                        'order': 14,
                        'symbol': 'S_14'
                    },
                    'K': {
                        'class_ids': ['C2', 'E', 'bC2', 'bE'],
                        'class_size': 7,
                        'double_class': '2C2',
                        'node': 'n04',
                        'order': 4,
                        'symbol': '2C_2'
                    },
                    'symbol': 'S_14 : 2C_2'
                },
                {
                    'H': {
                        'class_ids': ['C72', 'E', 'S143', 'bC7', 'bC73', 'bS14', 'bS145', 'i'],
                        'class_size': 1,
                        'double_class': 'S14',
                        'node': 'n10',
                        'order': 14,
                        'symbol': 'S_14'
                    },
                    'K': {
                        'class_ids': ['E', 'bE', 'bsd', 'sd'],
                        'class_size': 7,
                        'double_class': '2C1v',
                        'node': 'n06',
                        'order': 4,
                        'symbol': '2C_s'
                    },
                    'symbol': 'S_14 : 2C_s'
                },
                {
                    'H': {
                        'class_ids': ['C72', 'E', 'S14', 'S145', 'bC7', 'bC73', 'bS143', 'bi'],
                        'class_size': 1,
                        'double_class': 'S14b',
                        'node': 'n11',
                        'order': 14,
                        'symbol': 'S_14b'
                    },
                    'K': {
                        'class_ids': ['C2', 'E', 'bC2', 'bE'],
                        'class_size': 7,
                        'double_class': '2C2',
                        'node': 'n04',
                        'order': 4,
                        'symbol': '2C_2'
                    },
                    'symbol': 'S_14b : 2C_2'
                },
                {
                    'H': {
                        'class_ids': ['C72', 'E', 'S14', 'S145', 'bC7', 'bC73', 'bS143', 'bi'],
                        'class_size': 1,
                        'double_class': 'S14b',
                        'node': 'n11',
                        'order': 14,
                        'symbol': 'S_14b'
                    },
                    'K': {
                        'class_ids': ['E', 'bE', 'bsd', 'sd'],
                        'class_size': 7,
                        'double_class': '2C1v',
                        'node': 'n06',
                        'order': 4,
                        'symbol': '2C_s'
                    },
                    'symbol': 'S_14b : 2C_s'
                },
                {
                    'H': {
                        'class_ids': ['C72', 'E', 'bC7', 'bC73'],
                        'class_size': 1,
                        'double_class': 'C7',
                        'node': 'n07',
                        'order': 7,
                        'symbol': 'C_7'
                    },
                    'K': {
                        'class_ids': ['C2', 'E', 'bC2', 'bE', 'bi', 'bsd', 'i', 'sd'],
                        'class_size': 7,
                        'double_class': '2C2h',
                        'node': 'n08',
                        'order': 8,
                        'symbol': '2C_2h'
                    },
                    'symbol': 'C_7 : 2C_2h'
                }
            ],
            'su2_subgroup': {
                'double_class': '2D7',
                'improper_complements': [
                    {'double_class': 'S2', 'kind': 'direct', 'node': 'n02', 'symbol': 'C_i'},
                    {'double_class': 'S2b', 'kind': 'direct', 'node': 'n03', 'symbol': 'C_ib'}
                ],
                'index': 2,
                'node': 'n12',
                'symbol': '2D_7'
            }
        },
        'schur_multiplier': {'invariants': [2], 'order': 2},
        'su2_subgroup': '2D_7',
        'symbol': '2D_7d',
        'symmetry_number': 'rotation/D7d#/group/symmetry_number'
    },
    'harmonics': 'rotation/D7d#/fundamental_domain/harmonics',
    'invariants': {
        'binary': {
            'generators': [
                {'degree': 4, 'poly': {'2': Rational(1,1)}},
                {'degree': 14, 'poly': {'0': Rational(1,1), '14': Rational(-1,1)}},
                {'degree': 16, 'poly': {'1': Rational(1,1), '15': Rational(1,1)}}
            ],
            'hilbert_series': {
                'denominator': [4, 14],
                'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
            },
            'image_order': 28,
            'relation': {
                'degree': 32,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(-1,1)},
                    {'exponents': [1, 2, 0], 'value': Rational(1,1)},
                    {'exponents': [8, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'semi_invariants': [
                {
                    'generators': [
                        {'degree': 2, 'poly': {'1': Rational(1,1)}},
                        {'degree': 14, 'poly': {'0': Rational(1,1), '14': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [4, 14],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': 'A_2g',
                    'irrep_id': 'A2g'
                },
                {
                    'generators': [
                        {'degree': 7, 'poly': {'0': Rational(1,1), '7': Rational(-1,1)}},
                        {'degree': 9, 'poly': {'1': Rational(1,1), '8': Rational(1,1)}}
                    ],
                    'hilbert_series': {'denominator': [4, 14], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'irrep': '1E_7/2,g',
                    'irrep_id': '1E7hg'
                },
                {
                    'generators': [
                        {'degree': 7, 'poly': {'0': Rational(1,1), '7': Rational(1,1)}},
                        {'degree': 9, 'poly': {'1': Rational(1,1), '8': Rational(-1,1)}}
                    ],
                    'hilbert_series': {'denominator': [4, 14], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'irrep': '2E_7/2,g',
                    'irrep_id': '2E7hg'
                }
            ],
            'type': 'D_9'
        },
        'molien': {
            'irreps': [
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [4, 14],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg'
                },
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [4, 14],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg'
                },
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [4, 14],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [4], 'numerator': [1]},
                    'irrep': '1E_7/2,g',
                    'irrep_id': '1E7hg'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [4], 'numerator': [1]},
                    'irrep': '2E_7/2,g',
                    'irrep_id': '2E7hg'
                },
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [4, 14],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': 'E_1/2,u',
                    'irrep_id': 'E1hu'
                },
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [4, 14],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': 'E_3/2,u',
                    'irrep_id': 'E3hu'
                },
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [4, 14],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': 'E_5/2,u',
                    'irrep_id': 'E5hu'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [4], 'numerator': [1]},
                    'irrep': '1E_7/2,u',
                    'irrep_id': '1E7hu'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [4], 'numerator': [1]},
                    'irrep': '2E_7/2,u',
                    'irrep_id': '2E7hu'
                }
            ],
            'levels': [
                {
                    'dim': 2,
                    'hilbert_series': {'denominator': [2, 4], 'numerator': [1, 0, 0, 0, 1]},
                    'kind': 'complex pair',
                    'members': ['1E7hg', '2E7hg']
                },
                {
                    'dim': 2,
                    'hilbert_series': {'denominator': [2, 4], 'numerator': [1, 0, 0, 0, 1]},
                    'kind': 'complex pair',
                    'members': ['1E7hu', '2E7hu']
                }
            ]
        },
        'vector_pairs': 'rotation/D7d#/invariants/vector_pairs'
    },
    'jj_configurations': {
        'levels': [
            {
                'dim': 2,
                'kind': 'pseudoreal',
                'members': ['E1hg'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'E1hg', 'multiplicity': 1}]},
                    {'n': 2, 'terms': [{'irrep': 'A1g', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'pseudoreal',
                'members': ['E3hg'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'E3hg', 'multiplicity': 1}]},
                    {'n': 2, 'terms': [{'irrep': 'A1g', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'pseudoreal',
                'members': ['E5hg'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'E5hg', 'multiplicity': 1}]},
                    {'n': 2, 'terms': [{'irrep': 'A1g', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'complex pair',
                'members': ['1E7hg', '2E7hg'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                    {
                        'n': 1,
                        'terms': [{'irrep': '1E7hg', 'multiplicity': 1}, {'irrep': '2E7hg', 'multiplicity': 1}]
                    },
                    {'n': 2, 'terms': [{'irrep': 'A1g', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'pseudoreal',
                'members': ['E1hu'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'E1hu', 'multiplicity': 1}]},
                    {'n': 2, 'terms': [{'irrep': 'A1g', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'pseudoreal',
                'members': ['E3hu'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'E3hu', 'multiplicity': 1}]},
                    {'n': 2, 'terms': [{'irrep': 'A1g', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'pseudoreal',
                'members': ['E5hu'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'E5hu', 'multiplicity': 1}]},
                    {'n': 2, 'terms': [{'irrep': 'A1g', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'complex pair',
                'members': ['1E7hu', '2E7hu'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                    {
                        'n': 1,
                        'terms': [{'irrep': '1E7hu', 'multiplicity': 1}, {'irrep': '2E7hu', 'multiplicity': 1}]
                    },
                    {'n': 2, 'terms': [{'irrep': 'A1g', 'multiplicity': 1}]}
                ]
            }
        ],
        'rule': 'Lambda^n of the spinor level L, n = 0, ..., dim L: chi = e_n(g), n e_n = sum_{k=1}^{n} (-1)^(k-1) e_(n-k) chi_L(g^k); Lambda^(d-n)(L) = Lambda^n(L) (x) Lambda^d(L)'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D7d.json.gz',
        'levels': [
            {
                'dimension': 2,
                'level': 'E1hg',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'A2g', 'multiplicity': 1},
                        {'irrep': 'E1g', 'multiplicity': 1}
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
                    'axial': {
                        'denominator': [2, 14],
                        'numerator': [0, 2, 0, 0, 0, 0, 0, 3, 0, 1, 0, 0, 0, 1, 0, 1]
                    },
                    'polar': {
                        'denominator': [2, 14],
                        'numerator': [1, 0, 1, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 2]
                    }
                }
            },
            {
                'dimension': 2,
                'level': 'E3hg',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'A2g', 'multiplicity': 1},
                        {'irrep': 'E3g', 'multiplicity': 1}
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
                'rows': {'axial': {'count': [0, 1, 0, 2, 0]}, 'polar': {'count': [1, 0, 1, 0, 3]}},
                'series': {
                    'axial': {
                        'denominator': [2, 14],
                        'numerator': [0, 1, 0, 1, 0, 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 1]
                    },
                    'polar': {
                        'denominator': [2, 14],
                        'numerator': [1, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1, 0, 1, 0, 1]
                    }
                }
            },
            {
                'dimension': 2,
                'level': 'E5hg',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'A2g', 'multiplicity': 1},
                        {'irrep': 'E2g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'axial': [1], 'polar': [2]}
                },
                'rows': {'axial': {'count': [0, 1, 0, 2, 0]}, 'polar': {'count': [1, 0, 2, 0, 2]}},
                'series': {
                    'axial': {
                        'denominator': [2, 14],
                        'numerator': [0, 1, 0, 1, 0, 1, 0, 2, 0, 1, 0, 0, 0, 1, 0, 1]
                    },
                    'polar': {
                        'denominator': [2, 14],
                        'numerator': [1, 0, 1, 0, 0, 0, 1, 0, 2, 0, 1, 0, 1, 0, 1]
                    }
                }
            },
            {
                'dimension': 1,
                'level': '1E7hg',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 0, 'operator_span': 0, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 0, 0, 0, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {
                        'denominator': [2, 14],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'polar': {'denominator': [2, 14], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': '2E7hg',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 0, 'operator_span': 0, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 0, 0, 0, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {
                        'denominator': [2, 14],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'polar': {'denominator': [2, 14], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'level': 'E1hu',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'A2g', 'multiplicity': 1},
                        {'irrep': 'E1g', 'multiplicity': 1}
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
                    'axial': {
                        'denominator': [2, 14],
                        'numerator': [0, 2, 0, 0, 0, 0, 0, 3, 0, 1, 0, 0, 0, 1, 0, 1]
                    },
                    'polar': {
                        'denominator': [2, 14],
                        'numerator': [1, 0, 1, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 2]
                    }
                }
            },
            {
                'dimension': 2,
                'level': 'E3hu',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'A2g', 'multiplicity': 1},
                        {'irrep': 'E3g', 'multiplicity': 1}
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
                'rows': {'axial': {'count': [0, 1, 0, 2, 0]}, 'polar': {'count': [1, 0, 1, 0, 3]}},
                'series': {
                    'axial': {
                        'denominator': [2, 14],
                        'numerator': [0, 1, 0, 1, 0, 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 1]
                    },
                    'polar': {
                        'denominator': [2, 14],
                        'numerator': [1, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1, 0, 1, 0, 1]
                    }
                }
            },
            {
                'dimension': 2,
                'level': 'E5hu',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'A2g', 'multiplicity': 1},
                        {'irrep': 'E2g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'axial': [1], 'polar': [2]}
                },
                'rows': {'axial': {'count': [0, 1, 0, 2, 0]}, 'polar': {'count': [1, 0, 2, 0, 2]}},
                'series': {
                    'axial': {
                        'denominator': [2, 14],
                        'numerator': [0, 1, 0, 1, 0, 1, 0, 2, 0, 1, 0, 0, 0, 1, 0, 1]
                    },
                    'polar': {
                        'denominator': [2, 14],
                        'numerator': [1, 0, 1, 0, 0, 0, 1, 0, 2, 0, 1, 0, 1, 0, 1]
                    }
                }
            },
            {
                'dimension': 1,
                'level': '1E7hu',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 0, 'operator_span': 0, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 0, 0, 0, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {
                        'denominator': [2, 14],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'polar': {'denominator': [2, 14], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': '2E7hu',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 0, 'operator_span': 0, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 0, 0, 0, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {
                        'denominator': [2, 14],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'polar': {'denominator': [2, 14], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'A2g', 'multiplicity': 1},
                        {'irrep': 'E1g', 'multiplicity': 1}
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
                    'axial': {
                        'denominator': [2, 14],
                        'numerator': [0, 2, 0, 0, 0, 0, 0, 3, 0, 1, 0, 0, 0, 1, 0, 1]
                    },
                    'polar': {
                        'denominator': [2, 14],
                        'numerator': [1, 0, 1, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 2]
                    }
                }
            },
            {
                'dimension': 4,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 2},
                        {'irrep': 'A2g', 'multiplicity': 2},
                        {'irrep': 'E1g', 'multiplicity': 3},
                        {'irrep': 'E2g', 'multiplicity': 2},
                        {'irrep': 'E3g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 0,
                    'g_matrix_rank': 3,
                    'operator_span': 8,
                    'splits_first_order': {'axial': [1], 'polar': [0, 2]}
                },
                'rows': {'axial': {'count': [0, 5, 0, 8, 0]}, 'polar': {'count': [2, 0, 7, 0, 9]}},
                'series': {
                    'axial': {
                        'denominator': [2, 14],
                        'numerator': [0, 5, 0, 3, 0, 3, 0, 7, 0, 5, 0, 2, 0, 5, 0, 2]
                    },
                    'polar': {
                        'denominator': [2, 14],
                        'numerator': [2, 0, 5, 0, 2, 0, 5, 0, 7, 0, 3, 0, 3, 0, 5]
                    }
                }
            }
        ]
    },
    'orbifold': 'rotation/D7d#/orbifold',
    'schema': 'point-group-atlas/double/group/1',
    'spin_orbit_levels': {
        'levels': [
            {
                'orbital': 'A_1g',
                'orbital_id': 'A1g',
                'terms': [{'irrep': 'E_1/2,g', 'irrep_id': 'E1hg', 'multiplicity': 1}],
                'twoS': 1
            },
            {
                'orbital': 'A_1g',
                'orbital_id': 'A1g',
                'terms': [
                    {'irrep': 'A_2g', 'irrep_id': 'A2g', 'multiplicity': 1},
                    {'irrep': 'E_1g', 'irrep_id': 'E1g', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': 'A_1g',
                'orbital_id': 'A1g',
                'terms': [
                    {'irrep': 'E_1/2,g', 'irrep_id': 'E1hg', 'multiplicity': 1},
                    {'irrep': 'E_3/2,g', 'irrep_id': 'E3hg', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': 'A_1g',
                'orbital_id': 'A1g',
                'terms': [
                    {'irrep': 'A_1g', 'irrep_id': 'A1g', 'multiplicity': 1},
                    {'irrep': 'E_1g', 'irrep_id': 'E1g', 'multiplicity': 1},
                    {'irrep': 'E_2g', 'irrep_id': 'E2g', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': 'A_1g',
                'orbital_id': 'A1g',
                'terms': [
                    {'irrep': 'E_1/2,g', 'irrep_id': 'E1hg', 'multiplicity': 1},
                    {'irrep': 'E_3/2,g', 'irrep_id': 'E3hg', 'multiplicity': 1},
                    {'irrep': 'E_5/2,g', 'irrep_id': 'E5hg', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': 'A_1g',
                'orbital_id': 'A1g',
                'terms': [
                    {'irrep': 'A_2g', 'irrep_id': 'A2g', 'multiplicity': 1},
                    {'irrep': 'E_1g', 'irrep_id': 'E1g', 'multiplicity': 1},
                    {'irrep': 'E_2g', 'irrep_id': 'E2g', 'multiplicity': 1},
                    {'irrep': 'E_3g', 'irrep_id': 'E3g', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': 'A_1g',
                'orbital_id': 'A1g',
                'terms': [
                    {'irrep': 'E_1/2,g', 'irrep_id': 'E1hg', 'multiplicity': 1},
                    {'irrep': 'E_3/2,g', 'irrep_id': 'E3hg', 'multiplicity': 1},
                    {'irrep': 'E_5/2,g', 'irrep_id': 'E5hg', 'multiplicity': 1},
                    {'irrep': '1E_7/2,g', 'irrep_id': '1E7hg', 'multiplicity': 1},
                    {'irrep': '2E_7/2,g', 'irrep_id': '2E7hg', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': 'A_2g',
                'orbital_id': 'A2g',
                'terms': [{'irrep': 'E_1/2,g', 'irrep_id': 'E1hg', 'multiplicity': 1}],
                'twoS': 1
            },
            {
                'orbital': 'A_2g',
                'orbital_id': 'A2g',
                'terms': [
                    {'irrep': 'A_1g', 'irrep_id': 'A1g', 'multiplicity': 1},
                    {'irrep': 'E_1g', 'irrep_id': 'E1g', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': 'A_2g',
                'orbital_id': 'A2g',
                'terms': [
                    {'irrep': 'E_1/2,g', 'irrep_id': 'E1hg', 'multiplicity': 1},
                    {'irrep': 'E_3/2,g', 'irrep_id': 'E3hg', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': 'A_2g',
                'orbital_id': 'A2g',
                'terms': [
                    {'irrep': 'A_2g', 'irrep_id': 'A2g', 'multiplicity': 1},
                    {'irrep': 'E_1g', 'irrep_id': 'E1g', 'multiplicity': 1},
                    {'irrep': 'E_2g', 'irrep_id': 'E2g', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': 'A_2g',
                'orbital_id': 'A2g',
                'terms': [
                    {'irrep': 'E_1/2,g', 'irrep_id': 'E1hg', 'multiplicity': 1},
                    {'irrep': 'E_3/2,g', 'irrep_id': 'E3hg', 'multiplicity': 1},
                    {'irrep': 'E_5/2,g', 'irrep_id': 'E5hg', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': 'A_2g',
                'orbital_id': 'A2g',
                'terms': [
                    {'irrep': 'A_1g', 'irrep_id': 'A1g', 'multiplicity': 1},
                    {'irrep': 'E_1g', 'irrep_id': 'E1g', 'multiplicity': 1},
                    {'irrep': 'E_2g', 'irrep_id': 'E2g', 'multiplicity': 1},
                    {'irrep': 'E_3g', 'irrep_id': 'E3g', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': 'A_2g',
                'orbital_id': 'A2g',
                'terms': [
                    {'irrep': 'E_1/2,g', 'irrep_id': 'E1hg', 'multiplicity': 1},
                    {'irrep': 'E_3/2,g', 'irrep_id': 'E3hg', 'multiplicity': 1},
                    {'irrep': 'E_5/2,g', 'irrep_id': 'E5hg', 'multiplicity': 1},
                    {'irrep': '1E_7/2,g', 'irrep_id': '1E7hg', 'multiplicity': 1},
                    {'irrep': '2E_7/2,g', 'irrep_id': '2E7hg', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': 'E_1g',
                'orbital_id': 'E1g',
                'terms': [
                    {'irrep': 'E_1/2,g', 'irrep_id': 'E1hg', 'multiplicity': 1},
                    {'irrep': 'E_3/2,g', 'irrep_id': 'E3hg', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': 'E_1g',
                'orbital_id': 'E1g',
                'terms': [
                    {'irrep': 'A_1g', 'irrep_id': 'A1g', 'multiplicity': 1},
                    {'irrep': 'A_2g', 'irrep_id': 'A2g', 'multiplicity': 1},
                    {'irrep': 'E_1g', 'irrep_id': 'E1g', 'multiplicity': 1},
                    {'irrep': 'E_2g', 'irrep_id': 'E2g', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': 'E_1g',
                'orbital_id': 'E1g',
                'terms': [
                    {'irrep': 'E_1/2,g', 'irrep_id': 'E1hg', 'multiplicity': 2},
                    {'irrep': 'E_3/2,g', 'irrep_id': 'E3hg', 'multiplicity': 1},
                    {'irrep': 'E_5/2,g', 'irrep_id': 'E5hg', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': 'E_1g',
                'orbital_id': 'E1g',
                'terms': [
                    {'irrep': 'A_1g', 'irrep_id': 'A1g', 'multiplicity': 1},
                    {'irrep': 'A_2g', 'irrep_id': 'A2g', 'multiplicity': 1},
                    {'irrep': 'E_1g', 'irrep_id': 'E1g', 'multiplicity': 2},
                    {'irrep': 'E_2g', 'irrep_id': 'E2g', 'multiplicity': 1},
                    {'irrep': 'E_3g', 'irrep_id': 'E3g', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': 'E_1g',
                'orbital_id': 'E1g',
                'terms': [
                    {'irrep': 'E_1/2,g', 'irrep_id': 'E1hg', 'multiplicity': 2},
                    {'irrep': 'E_3/2,g', 'irrep_id': 'E3hg', 'multiplicity': 2},
                    {'irrep': 'E_5/2,g', 'irrep_id': 'E5hg', 'multiplicity': 1},
                    {'irrep': '1E_7/2,g', 'irrep_id': '1E7hg', 'multiplicity': 1},
                    {'irrep': '2E_7/2,g', 'irrep_id': '2E7hg', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': 'E_1g',
                'orbital_id': 'E1g',
                'terms': [
                    {'irrep': 'A_1g', 'irrep_id': 'A1g', 'multiplicity': 1},
                    {'irrep': 'A_2g', 'irrep_id': 'A2g', 'multiplicity': 1},
                    {'irrep': 'E_1g', 'irrep_id': 'E1g', 'multiplicity': 2},
                    {'irrep': 'E_2g', 'irrep_id': 'E2g', 'multiplicity': 2},
                    {'irrep': 'E_3g', 'irrep_id': 'E3g', 'multiplicity': 2}
                ],
                'twoS': 6
            },
            {
                'orbital': 'E_1g',
                'orbital_id': 'E1g',
                'terms': [
                    {'irrep': 'E_1/2,g', 'irrep_id': 'E1hg', 'multiplicity': 2},
                    {'irrep': 'E_3/2,g', 'irrep_id': 'E3hg', 'multiplicity': 2},
                    {'irrep': 'E_5/2,g', 'irrep_id': 'E5hg', 'multiplicity': 3},
                    {'irrep': '1E_7/2,g', 'irrep_id': '1E7hg', 'multiplicity': 1},
                    {'irrep': '2E_7/2,g', 'irrep_id': '2E7hg', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': 'E_2g',
                'orbital_id': 'E2g',
                'terms': [
                    {'irrep': 'E_3/2,g', 'irrep_id': 'E3hg', 'multiplicity': 1},
                    {'irrep': 'E_5/2,g', 'irrep_id': 'E5hg', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': 'E_2g',
                'orbital_id': 'E2g',
                'terms': [
                    {'irrep': 'E_1g', 'irrep_id': 'E1g', 'multiplicity': 1},
                    {'irrep': 'E_2g', 'irrep_id': 'E2g', 'multiplicity': 1},
                    {'irrep': 'E_3g', 'irrep_id': 'E3g', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': 'E_2g',
                'orbital_id': 'E2g',
                'terms': [
                    {'irrep': 'E_1/2,g', 'irrep_id': 'E1hg', 'multiplicity': 1},
                    {'irrep': 'E_3/2,g', 'irrep_id': 'E3hg', 'multiplicity': 1},
                    {'irrep': 'E_5/2,g', 'irrep_id': 'E5hg', 'multiplicity': 1},
                    {'irrep': '1E_7/2,g', 'irrep_id': '1E7hg', 'multiplicity': 1},
                    {'irrep': '2E_7/2,g', 'irrep_id': '2E7hg', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': 'E_2g',
                'orbital_id': 'E2g',
                'terms': [
                    {'irrep': 'A_1g', 'irrep_id': 'A1g', 'multiplicity': 1},
                    {'irrep': 'A_2g', 'irrep_id': 'A2g', 'multiplicity': 1},
                    {'irrep': 'E_1g', 'irrep_id': 'E1g', 'multiplicity': 1},
                    {'irrep': 'E_2g', 'irrep_id': 'E2g', 'multiplicity': 1},
                    {'irrep': 'E_3g', 'irrep_id': 'E3g', 'multiplicity': 2}
                ],
                'twoS': 4
            },
            {
                'orbital': 'E_2g',
                'orbital_id': 'E2g',
                'terms': [
                    {'irrep': 'E_1/2,g', 'irrep_id': 'E1hg', 'multiplicity': 2},
                    {'irrep': 'E_3/2,g', 'irrep_id': 'E3hg', 'multiplicity': 1},
                    {'irrep': 'E_5/2,g', 'irrep_id': 'E5hg', 'multiplicity': 2},
                    {'irrep': '1E_7/2,g', 'irrep_id': '1E7hg', 'multiplicity': 1},
                    {'irrep': '2E_7/2,g', 'irrep_id': '2E7hg', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': 'E_2g',
                'orbital_id': 'E2g',
                'terms': [
                    {'irrep': 'A_1g', 'irrep_id': 'A1g', 'multiplicity': 1},
                    {'irrep': 'A_2g', 'irrep_id': 'A2g', 'multiplicity': 1},
                    {'irrep': 'E_1g', 'irrep_id': 'E1g', 'multiplicity': 2},
                    {'irrep': 'E_2g', 'irrep_id': 'E2g', 'multiplicity': 2},
                    {'irrep': 'E_3g', 'irrep_id': 'E3g', 'multiplicity': 2}
                ],
                'twoS': 6
            },
            {
                'orbital': 'E_2g',
                'orbital_id': 'E2g',
                'terms': [
                    {'irrep': 'E_1/2,g', 'irrep_id': 'E1hg', 'multiplicity': 2},
                    {'irrep': 'E_3/2,g', 'irrep_id': 'E3hg', 'multiplicity': 3},
                    {'irrep': 'E_5/2,g', 'irrep_id': 'E5hg', 'multiplicity': 2},
                    {'irrep': '1E_7/2,g', 'irrep_id': '1E7hg', 'multiplicity': 1},
                    {'irrep': '2E_7/2,g', 'irrep_id': '2E7hg', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': 'E_3g',
                'orbital_id': 'E3g',
                'terms': [
                    {'irrep': 'E_5/2,g', 'irrep_id': 'E5hg', 'multiplicity': 1},
                    {'irrep': '1E_7/2,g', 'irrep_id': '1E7hg', 'multiplicity': 1},
                    {'irrep': '2E_7/2,g', 'irrep_id': '2E7hg', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': 'E_3g',
                'orbital_id': 'E3g',
                'terms': [
                    {'irrep': 'E_2g', 'irrep_id': 'E2g', 'multiplicity': 1},
                    {'irrep': 'E_3g', 'irrep_id': 'E3g', 'multiplicity': 2}
                ],
                'twoS': 2
            },
            {
                'orbital': 'E_3g',
                'orbital_id': 'E3g',
                'terms': [
                    {'irrep': 'E_3/2,g', 'irrep_id': 'E3hg', 'multiplicity': 1},
                    {'irrep': 'E_5/2,g', 'irrep_id': 'E5hg', 'multiplicity': 2},
                    {'irrep': '1E_7/2,g', 'irrep_id': '1E7hg', 'multiplicity': 1},
                    {'irrep': '2E_7/2,g', 'irrep_id': '2E7hg', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': 'E_3g',
                'orbital_id': 'E3g',
                'terms': [
                    {'irrep': 'E_1g', 'irrep_id': 'E1g', 'multiplicity': 1},
                    {'irrep': 'E_2g', 'irrep_id': 'E2g', 'multiplicity': 2},
                    {'irrep': 'E_3g', 'irrep_id': 'E3g', 'multiplicity': 2}
                ],
                'twoS': 4
            },
            {
                'orbital': 'E_3g',
                'orbital_id': 'E3g',
                'terms': [
                    {'irrep': 'E_1/2,g', 'irrep_id': 'E1hg', 'multiplicity': 1},
                    {'irrep': 'E_3/2,g', 'irrep_id': 'E3hg', 'multiplicity': 2},
                    {'irrep': 'E_5/2,g', 'irrep_id': 'E5hg', 'multiplicity': 2},
                    {'irrep': '1E_7/2,g', 'irrep_id': '1E7hg', 'multiplicity': 1},
                    {'irrep': '2E_7/2,g', 'irrep_id': '2E7hg', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': 'E_3g',
                'orbital_id': 'E3g',
                'terms': [
                    {'irrep': 'A_1g', 'irrep_id': 'A1g', 'multiplicity': 1},
                    {'irrep': 'A_2g', 'irrep_id': 'A2g', 'multiplicity': 1},
                    {'irrep': 'E_1g', 'irrep_id': 'E1g', 'multiplicity': 2},
                    {'irrep': 'E_2g', 'irrep_id': 'E2g', 'multiplicity': 2},
                    {'irrep': 'E_3g', 'irrep_id': 'E3g', 'multiplicity': 2}
                ],
                'twoS': 6
            },
            {
                'orbital': 'E_3g',
                'orbital_id': 'E3g',
                'terms': [
                    {'irrep': 'E_1/2,g', 'irrep_id': 'E1hg', 'multiplicity': 3},
                    {'irrep': 'E_3/2,g', 'irrep_id': 'E3hg', 'multiplicity': 2},
                    {'irrep': 'E_5/2,g', 'irrep_id': 'E5hg', 'multiplicity': 2},
                    {'irrep': '1E_7/2,g', 'irrep_id': '1E7hg', 'multiplicity': 1},
                    {'irrep': '2E_7/2,g', 'irrep_id': '2E7hg', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': 'A_1u',
                'orbital_id': 'A1u',
                'terms': [{'irrep': 'E_1/2,u', 'irrep_id': 'E1hu', 'multiplicity': 1}],
                'twoS': 1
            },
            {
                'orbital': 'A_1u',
                'orbital_id': 'A1u',
                'terms': [
                    {'irrep': 'A_2u', 'irrep_id': 'A2u', 'multiplicity': 1},
                    {'irrep': 'E_1u', 'irrep_id': 'E1u', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': 'A_1u',
                'orbital_id': 'A1u',
                'terms': [
                    {'irrep': 'E_1/2,u', 'irrep_id': 'E1hu', 'multiplicity': 1},
                    {'irrep': 'E_3/2,u', 'irrep_id': 'E3hu', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': 'A_1u',
                'orbital_id': 'A1u',
                'terms': [
                    {'irrep': 'A_1u', 'irrep_id': 'A1u', 'multiplicity': 1},
                    {'irrep': 'E_1u', 'irrep_id': 'E1u', 'multiplicity': 1},
                    {'irrep': 'E_2u', 'irrep_id': 'E2u', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': 'A_1u',
                'orbital_id': 'A1u',
                'terms': [
                    {'irrep': 'E_1/2,u', 'irrep_id': 'E1hu', 'multiplicity': 1},
                    {'irrep': 'E_3/2,u', 'irrep_id': 'E3hu', 'multiplicity': 1},
                    {'irrep': 'E_5/2,u', 'irrep_id': 'E5hu', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': 'A_1u',
                'orbital_id': 'A1u',
                'terms': [
                    {'irrep': 'A_2u', 'irrep_id': 'A2u', 'multiplicity': 1},
                    {'irrep': 'E_1u', 'irrep_id': 'E1u', 'multiplicity': 1},
                    {'irrep': 'E_2u', 'irrep_id': 'E2u', 'multiplicity': 1},
                    {'irrep': 'E_3u', 'irrep_id': 'E3u', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': 'A_1u',
                'orbital_id': 'A1u',
                'terms': [
                    {'irrep': 'E_1/2,u', 'irrep_id': 'E1hu', 'multiplicity': 1},
                    {'irrep': 'E_3/2,u', 'irrep_id': 'E3hu', 'multiplicity': 1},
                    {'irrep': 'E_5/2,u', 'irrep_id': 'E5hu', 'multiplicity': 1},
                    {'irrep': '1E_7/2,u', 'irrep_id': '1E7hu', 'multiplicity': 1},
                    {'irrep': '2E_7/2,u', 'irrep_id': '2E7hu', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': 'A_2u',
                'orbital_id': 'A2u',
                'terms': [{'irrep': 'E_1/2,u', 'irrep_id': 'E1hu', 'multiplicity': 1}],
                'twoS': 1
            },
            {
                'orbital': 'A_2u',
                'orbital_id': 'A2u',
                'terms': [
                    {'irrep': 'A_1u', 'irrep_id': 'A1u', 'multiplicity': 1},
                    {'irrep': 'E_1u', 'irrep_id': 'E1u', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': 'A_2u',
                'orbital_id': 'A2u',
                'terms': [
                    {'irrep': 'E_1/2,u', 'irrep_id': 'E1hu', 'multiplicity': 1},
                    {'irrep': 'E_3/2,u', 'irrep_id': 'E3hu', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': 'A_2u',
                'orbital_id': 'A2u',
                'terms': [
                    {'irrep': 'A_2u', 'irrep_id': 'A2u', 'multiplicity': 1},
                    {'irrep': 'E_1u', 'irrep_id': 'E1u', 'multiplicity': 1},
                    {'irrep': 'E_2u', 'irrep_id': 'E2u', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': 'A_2u',
                'orbital_id': 'A2u',
                'terms': [
                    {'irrep': 'E_1/2,u', 'irrep_id': 'E1hu', 'multiplicity': 1},
                    {'irrep': 'E_3/2,u', 'irrep_id': 'E3hu', 'multiplicity': 1},
                    {'irrep': 'E_5/2,u', 'irrep_id': 'E5hu', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': 'A_2u',
                'orbital_id': 'A2u',
                'terms': [
                    {'irrep': 'A_1u', 'irrep_id': 'A1u', 'multiplicity': 1},
                    {'irrep': 'E_1u', 'irrep_id': 'E1u', 'multiplicity': 1},
                    {'irrep': 'E_2u', 'irrep_id': 'E2u', 'multiplicity': 1},
                    {'irrep': 'E_3u', 'irrep_id': 'E3u', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': 'A_2u',
                'orbital_id': 'A2u',
                'terms': [
                    {'irrep': 'E_1/2,u', 'irrep_id': 'E1hu', 'multiplicity': 1},
                    {'irrep': 'E_3/2,u', 'irrep_id': 'E3hu', 'multiplicity': 1},
                    {'irrep': 'E_5/2,u', 'irrep_id': 'E5hu', 'multiplicity': 1},
                    {'irrep': '1E_7/2,u', 'irrep_id': '1E7hu', 'multiplicity': 1},
                    {'irrep': '2E_7/2,u', 'irrep_id': '2E7hu', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': 'E_1u',
                'orbital_id': 'E1u',
                'terms': [
                    {'irrep': 'E_1/2,u', 'irrep_id': 'E1hu', 'multiplicity': 1},
                    {'irrep': 'E_3/2,u', 'irrep_id': 'E3hu', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': 'E_1u',
                'orbital_id': 'E1u',
                'terms': [
                    {'irrep': 'A_1u', 'irrep_id': 'A1u', 'multiplicity': 1},
                    {'irrep': 'A_2u', 'irrep_id': 'A2u', 'multiplicity': 1},
                    {'irrep': 'E_1u', 'irrep_id': 'E1u', 'multiplicity': 1},
                    {'irrep': 'E_2u', 'irrep_id': 'E2u', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': 'E_1u',
                'orbital_id': 'E1u',
                'terms': [
                    {'irrep': 'E_1/2,u', 'irrep_id': 'E1hu', 'multiplicity': 2},
                    {'irrep': 'E_3/2,u', 'irrep_id': 'E3hu', 'multiplicity': 1},
                    {'irrep': 'E_5/2,u', 'irrep_id': 'E5hu', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': 'E_1u',
                'orbital_id': 'E1u',
                'terms': [
                    {'irrep': 'A_1u', 'irrep_id': 'A1u', 'multiplicity': 1},
                    {'irrep': 'A_2u', 'irrep_id': 'A2u', 'multiplicity': 1},
                    {'irrep': 'E_1u', 'irrep_id': 'E1u', 'multiplicity': 2},
                    {'irrep': 'E_2u', 'irrep_id': 'E2u', 'multiplicity': 1},
                    {'irrep': 'E_3u', 'irrep_id': 'E3u', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': 'E_1u',
                'orbital_id': 'E1u',
                'terms': [
                    {'irrep': 'E_1/2,u', 'irrep_id': 'E1hu', 'multiplicity': 2},
                    {'irrep': 'E_3/2,u', 'irrep_id': 'E3hu', 'multiplicity': 2},
                    {'irrep': 'E_5/2,u', 'irrep_id': 'E5hu', 'multiplicity': 1},
                    {'irrep': '1E_7/2,u', 'irrep_id': '1E7hu', 'multiplicity': 1},
                    {'irrep': '2E_7/2,u', 'irrep_id': '2E7hu', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': 'E_1u',
                'orbital_id': 'E1u',
                'terms': [
                    {'irrep': 'A_1u', 'irrep_id': 'A1u', 'multiplicity': 1},
                    {'irrep': 'A_2u', 'irrep_id': 'A2u', 'multiplicity': 1},
                    {'irrep': 'E_1u', 'irrep_id': 'E1u', 'multiplicity': 2},
                    {'irrep': 'E_2u', 'irrep_id': 'E2u', 'multiplicity': 2},
                    {'irrep': 'E_3u', 'irrep_id': 'E3u', 'multiplicity': 2}
                ],
                'twoS': 6
            },
            {
                'orbital': 'E_1u',
                'orbital_id': 'E1u',
                'terms': [
                    {'irrep': 'E_1/2,u', 'irrep_id': 'E1hu', 'multiplicity': 2},
                    {'irrep': 'E_3/2,u', 'irrep_id': 'E3hu', 'multiplicity': 2},
                    {'irrep': 'E_5/2,u', 'irrep_id': 'E5hu', 'multiplicity': 3},
                    {'irrep': '1E_7/2,u', 'irrep_id': '1E7hu', 'multiplicity': 1},
                    {'irrep': '2E_7/2,u', 'irrep_id': '2E7hu', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': 'E_2u',
                'orbital_id': 'E2u',
                'terms': [
                    {'irrep': 'E_3/2,u', 'irrep_id': 'E3hu', 'multiplicity': 1},
                    {'irrep': 'E_5/2,u', 'irrep_id': 'E5hu', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': 'E_2u',
                'orbital_id': 'E2u',
                'terms': [
                    {'irrep': 'E_1u', 'irrep_id': 'E1u', 'multiplicity': 1},
                    {'irrep': 'E_2u', 'irrep_id': 'E2u', 'multiplicity': 1},
                    {'irrep': 'E_3u', 'irrep_id': 'E3u', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': 'E_2u',
                'orbital_id': 'E2u',
                'terms': [
                    {'irrep': 'E_1/2,u', 'irrep_id': 'E1hu', 'multiplicity': 1},
                    {'irrep': 'E_3/2,u', 'irrep_id': 'E3hu', 'multiplicity': 1},
                    {'irrep': 'E_5/2,u', 'irrep_id': 'E5hu', 'multiplicity': 1},
                    {'irrep': '1E_7/2,u', 'irrep_id': '1E7hu', 'multiplicity': 1},
                    {'irrep': '2E_7/2,u', 'irrep_id': '2E7hu', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': 'E_2u',
                'orbital_id': 'E2u',
                'terms': [
                    {'irrep': 'A_1u', 'irrep_id': 'A1u', 'multiplicity': 1},
                    {'irrep': 'A_2u', 'irrep_id': 'A2u', 'multiplicity': 1},
                    {'irrep': 'E_1u', 'irrep_id': 'E1u', 'multiplicity': 1},
                    {'irrep': 'E_2u', 'irrep_id': 'E2u', 'multiplicity': 1},
                    {'irrep': 'E_3u', 'irrep_id': 'E3u', 'multiplicity': 2}
                ],
                'twoS': 4
            },
            {
                'orbital': 'E_2u',
                'orbital_id': 'E2u',
                'terms': [
                    {'irrep': 'E_1/2,u', 'irrep_id': 'E1hu', 'multiplicity': 2},
                    {'irrep': 'E_3/2,u', 'irrep_id': 'E3hu', 'multiplicity': 1},
                    {'irrep': 'E_5/2,u', 'irrep_id': 'E5hu', 'multiplicity': 2},
                    {'irrep': '1E_7/2,u', 'irrep_id': '1E7hu', 'multiplicity': 1},
                    {'irrep': '2E_7/2,u', 'irrep_id': '2E7hu', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': 'E_2u',
                'orbital_id': 'E2u',
                'terms': [
                    {'irrep': 'A_1u', 'irrep_id': 'A1u', 'multiplicity': 1},
                    {'irrep': 'A_2u', 'irrep_id': 'A2u', 'multiplicity': 1},
                    {'irrep': 'E_1u', 'irrep_id': 'E1u', 'multiplicity': 2},
                    {'irrep': 'E_2u', 'irrep_id': 'E2u', 'multiplicity': 2},
                    {'irrep': 'E_3u', 'irrep_id': 'E3u', 'multiplicity': 2}
                ],
                'twoS': 6
            },
            {
                'orbital': 'E_2u',
                'orbital_id': 'E2u',
                'terms': [
                    {'irrep': 'E_1/2,u', 'irrep_id': 'E1hu', 'multiplicity': 2},
                    {'irrep': 'E_3/2,u', 'irrep_id': 'E3hu', 'multiplicity': 3},
                    {'irrep': 'E_5/2,u', 'irrep_id': 'E5hu', 'multiplicity': 2},
                    {'irrep': '1E_7/2,u', 'irrep_id': '1E7hu', 'multiplicity': 1},
                    {'irrep': '2E_7/2,u', 'irrep_id': '2E7hu', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': 'E_3u',
                'orbital_id': 'E3u',
                'terms': [
                    {'irrep': 'E_5/2,u', 'irrep_id': 'E5hu', 'multiplicity': 1},
                    {'irrep': '1E_7/2,u', 'irrep_id': '1E7hu', 'multiplicity': 1},
                    {'irrep': '2E_7/2,u', 'irrep_id': '2E7hu', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': 'E_3u',
                'orbital_id': 'E3u',
                'terms': [
                    {'irrep': 'E_2u', 'irrep_id': 'E2u', 'multiplicity': 1},
                    {'irrep': 'E_3u', 'irrep_id': 'E3u', 'multiplicity': 2}
                ],
                'twoS': 2
            },
            {
                'orbital': 'E_3u',
                'orbital_id': 'E3u',
                'terms': [
                    {'irrep': 'E_3/2,u', 'irrep_id': 'E3hu', 'multiplicity': 1},
                    {'irrep': 'E_5/2,u', 'irrep_id': 'E5hu', 'multiplicity': 2},
                    {'irrep': '1E_7/2,u', 'irrep_id': '1E7hu', 'multiplicity': 1},
                    {'irrep': '2E_7/2,u', 'irrep_id': '2E7hu', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': 'E_3u',
                'orbital_id': 'E3u',
                'terms': [
                    {'irrep': 'E_1u', 'irrep_id': 'E1u', 'multiplicity': 1},
                    {'irrep': 'E_2u', 'irrep_id': 'E2u', 'multiplicity': 2},
                    {'irrep': 'E_3u', 'irrep_id': 'E3u', 'multiplicity': 2}
                ],
                'twoS': 4
            },
            {
                'orbital': 'E_3u',
                'orbital_id': 'E3u',
                'terms': [
                    {'irrep': 'E_1/2,u', 'irrep_id': 'E1hu', 'multiplicity': 1},
                    {'irrep': 'E_3/2,u', 'irrep_id': 'E3hu', 'multiplicity': 2},
                    {'irrep': 'E_5/2,u', 'irrep_id': 'E5hu', 'multiplicity': 2},
                    {'irrep': '1E_7/2,u', 'irrep_id': '1E7hu', 'multiplicity': 1},
                    {'irrep': '2E_7/2,u', 'irrep_id': '2E7hu', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': 'E_3u',
                'orbital_id': 'E3u',
                'terms': [
                    {'irrep': 'A_1u', 'irrep_id': 'A1u', 'multiplicity': 1},
                    {'irrep': 'A_2u', 'irrep_id': 'A2u', 'multiplicity': 1},
                    {'irrep': 'E_1u', 'irrep_id': 'E1u', 'multiplicity': 2},
                    {'irrep': 'E_2u', 'irrep_id': 'E2u', 'multiplicity': 2},
                    {'irrep': 'E_3u', 'irrep_id': 'E3u', 'multiplicity': 2}
                ],
                'twoS': 6
            },
            {
                'orbital': 'E_3u',
                'orbital_id': 'E3u',
                'terms': [
                    {'irrep': 'E_1/2,u', 'irrep_id': 'E1hu', 'multiplicity': 3},
                    {'irrep': 'E_3/2,u', 'irrep_id': 'E3hu', 'multiplicity': 2},
                    {'irrep': 'E_5/2,u', 'irrep_id': 'E5hu', 'multiplicity': 2},
                    {'irrep': '1E_7/2,u', 'irrep_id': '1E7hu', 'multiplicity': 1},
                    {'irrep': '2E_7/2,u', 'irrep_id': '2E7hu', 'multiplicity': 1}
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
                                'irrep': 'E_1/2,g',
                                'irrep_id': 'E1hg',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'c': Rational(1,1), 'function': 's', 'twoMs': -1}], 'mu': 1},
                                    {'components': [{'c': Rational(1,1), 'function': 's', 'twoMs': 1}], 'mu': 2}
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': 'A_1g',
                        'orbital_id': 'A1g'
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
                                'irrep': 'E_1/2,u',
                                'irrep_id': 'E1hu',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_z', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_z', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': 'A_2u',
                        'orbital_id': 'A2u'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 2,
                                'irrep': 'E_1/2,u',
                                'irrep_id': 'E1hu',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_x', 'twoMs': 1},
                                            {'c': Rational(1,1), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_x', 'twoMs': -1},
                                            {'c': Rational(-1,1), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_3/2,u',
                                'irrep_id': 'E3hu',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_x', 'twoMs': -1},
                                            {'c': Rational(1,1), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_x', 'twoMs': 1},
                                            {'c': Rational(1,1), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': 'E_1u',
                        'orbital_id': 'E1u'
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
                                'irrep': 'E_1/2,g',
                                'irrep_id': 'E1hg',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'c': Rational(1,1), 'function': 'd_z2', 'twoMs': -1}], 'mu': 1},
                                    {'components': [{'c': Rational(1,1), 'function': 'd_z2', 'twoMs': 1}], 'mu': 2}
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': 'A_1g',
                        'orbital_id': 'A1g'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 2,
                                'irrep': 'E_1/2,g',
                                'irrep_id': 'E1hg',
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
                                'irrep': 'E_3/2,g',
                                'irrep_id': 'E3hg',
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
                        'orbital': 'E_1g',
                        'orbital_id': 'E1g'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 2,
                                'irrep': 'E_3/2,g',
                                'irrep_id': 'E3hg',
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
                                'irrep': 'E_5/2,g',
                                'irrep_id': 'E5hg',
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
                        'orbital': 'E_2g',
                        'orbital_id': 'E2g'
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
                                'irrep': 'E_1/2,u',
                                'irrep_id': 'E1hu',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_z3', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_z3', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': 'A_2u',
                        'orbital_id': 'A2u'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 2,
                                'irrep': 'E_1/2,u',
                                'irrep_id': 'E1hu',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xz2', 'twoMs': 1},
                                            {'c': Rational(1,1), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xz2', 'twoMs': -1},
                                            {'c': Rational(-1,1), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_3/2,u',
                                'irrep_id': 'E3hu',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xz2', 'twoMs': -1},
                                            {'c': Rational(1,1), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xz2', 'twoMs': 1},
                                            {'c': Rational(1,1), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': 'E_1u',
                        'orbital_id': 'E1u'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 2,
                                'irrep': 'E_3/2,u',
                                'irrep_id': 'E3hu',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {'c': Rational(2,1), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {'c': Rational(-2,1), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_5/2,u',
                                'irrep_id': 'E5hu',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {'c': Rational(2,1), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {'c': Rational(2,1), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': 'E_2u',
                        'orbital_id': 'E2u'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 2,
                                'irrep': 'E_5/2,u',
                                'irrep_id': 'E5hu',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {'c': Rational(1,1), 'function': 'f_y(3x2-y2)', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {'c': Rational(-1,1), 'function': 'f_y(3x2-y2)', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': '1E_7/2,u',
                                'irrep_id': '1E7hu',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'f_x(x2-3y2)', 'twoMs': 1},
                                            {'c': Rational(1,1), 'function': 'f_x(x2-3y2)', 'twoMs': -1},
                                            {
                                                'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': '2E_7/2,u',
                                'irrep_id': '2E7hu',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(-1,1), 'function': 'f_x(x2-3y2)', 'twoMs': 1},
                                            {'c': Rational(1,1), 'function': 'f_x(x2-3y2)', 'twoMs': -1},
                                            {
                                                'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': 'E_3u',
                        'orbital_id': 'E3u'
                    }
                ],
                'shell': 'f'
            }
        ]
    },
    'subduction_basis': {
        'allowed_m': {
            'modulus': 7,
            'residues': [
                {'irrep': 'E_1/2,g', 'irrep_id': 'E1hg', 'residues': [1, 6]},
                {'irrep': 'E_3/2,g', 'irrep_id': 'E3hg', 'residues': [3, 4]},
                {'irrep': 'E_5/2,g', 'irrep_id': 'E5hg', 'residues': [2, 5]},
                {'irrep': '1E_7/2,g', 'irrep_id': '1E7hg', 'residues': [0]},
                {'irrep': '2E_7/2,g', 'irrep_id': '2E7hg', 'residues': [0]},
                {'irrep': 'E_1/2,u', 'irrep_id': 'E1hu', 'residues': []},
                {'irrep': 'E_3/2,u', 'irrep_id': 'E3hu', 'residues': []},
                {'irrep': 'E_5/2,u', 'irrep_id': 'E5hu', 'residues': []},
                {'irrep': '1E_7/2,u', 'irrep_id': '1E7hu', 'residues': []},
                {'irrep': '2E_7/2,u', 'irrep_id': '2E7hu', 'residues': []}
            ]
        },
        'closed_form': {
            'abelian_index': 2,
            'abelian_part': '2S_2N',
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
                    'formula': 'floor(2J/14) + floor((2J+1)/14) + 1',
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg'
                },
                {'formula': 'floor((2J+4)/7)', 'irrep': 'E_3/2,g', 'irrep_id': 'E3hg'},
                {
                    'formula': 'floor((2J+5)/14) + floor((2J+9)/14)',
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg'
                },
                {'formula': 'floor((2J+7)/14)', 'irrep': '1E_7/2,g', 'irrep_id': '1E7hg'},
                {'formula': 'floor((2J+7)/14)', 'irrep': '2E_7/2,g', 'irrep_id': '2E7hg'},
                {'formula': '0', 'irrep': 'E_1/2,u', 'irrep_id': 'E1hu'},
                {'formula': '0', 'irrep': 'E_3/2,u', 'irrep_id': 'E3hu'},
                {'formula': '0', 'irrep': 'E_5/2,u', 'irrep_id': 'E5hu'},
                {'formula': '0', 'irrep': '1E_7/2,u', 'irrep_id': '1E7hu'},
                {'formula': '0', 'irrep': '2E_7/2,u', 'irrep_id': '2E7hu'}
            ],
            'parity_label_map': {
                '1E_7/2,g': '1E_7/2,u',
                '1E_7/2,u': '1E_7/2,g',
                '2E_7/2,g': '2E_7/2,u',
                '2E_7/2,u': '2E_7/2,g',
                'E_1/2,g': 'E_1/2,u',
                'E_1/2,u': 'E_1/2,g',
                'E_3/2,g': 'E_3/2,u',
                'E_3/2,u': 'E_3/2,g',
                'E_5/2,g': 'E_5/2,u',
                'E_5/2,u': 'E_5/2,g'
            },
            'parity_rule': 'D^(j,-1)|2G = (D^(j,+1)|2G) (x) det: at parity -1 a block keeps its kets and its label is multiplied by det (parity_label_map); inside a 2-dimensional block the partner order, c and the factor i are set again at that parity',
            'structure_theorem': 'A = 2G n 2C_infh acts diagonally on |j,m>; either 2G = A (abelian) or [2G:A] = 2 with the coset generated by one flip (the field flip: the lift (C_2x, 0) or (sigma_v(xz), 0)) sending |j,m> to a multiple of |j,-m>'
        },
        'enumerated': {
            'block_count': 75,
            'blocks': [
                {
                    'dim': 2,
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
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
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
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
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg',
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
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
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
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg',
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
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg',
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
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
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
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg',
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
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg',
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
                    'dim': 1,
                    'irrep': '1E_7/2,g',
                    'irrep_id': '1E7hg',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_sign': Rational(-1,1),
                    'seed_twoM': 7,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(-1,1), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'dim': 1,
                    'irrep': '2E_7/2,g',
                    'irrep_id': '2E7hg',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_sign': Rational(1,1),
                    'seed_twoM': 7,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(1,1), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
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
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg',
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
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg',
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
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 9,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 1,
                    'irrep': '1E_7/2,g',
                    'irrep_id': '1E7hg',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_sign': Rational(1,1),
                    'seed_twoM': 7,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(1,1), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'dim': 1,
                    'irrep': '2E_7/2,g',
                    'irrep_id': '2E7hg',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_sign': Rational(-1,1),
                    'seed_twoM': 7,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(-1,1), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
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
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg',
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
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 11,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg',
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
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 9,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 1,
                    'irrep': '1E_7/2,g',
                    'irrep_id': '1E7hg',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_sign': Rational(-1,1),
                    'seed_twoM': 7,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(-1,1), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'dim': 1,
                    'irrep': '2E_7/2,g',
                    'irrep_id': '2E7hg',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_sign': Rational(1,1),
                    'seed_twoM': 7,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(1,1), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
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
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 13,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg',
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
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 11,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg',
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
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 9,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 1,
                    'irrep': '1E_7/2,g',
                    'irrep_id': '1E7hg',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_sign': Rational(1,1),
                    'seed_twoM': 7,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(1,1), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'dim': 1,
                    'irrep': '2E_7/2,g',
                    'irrep_id': '2E7hg',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_sign': Rational(-1,1),
                    'seed_twoM': 7,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(-1,1), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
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
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 13,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
                    'kappa': 3,
                    'kind': 'partner_pair',
                    'seed_twoM': 15,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -15}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 15}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg',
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
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 11,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg',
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
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 9,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 1,
                    'irrep': '1E_7/2,g',
                    'irrep_id': '1E7hg',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_sign': Rational(-1,1),
                    'seed_twoM': 7,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(-1,1), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'dim': 1,
                    'irrep': '2E_7/2,g',
                    'irrep_id': '2E7hg',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_sign': Rational(1,1),
                    'seed_twoM': 7,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(1,1), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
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
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 13,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
                    'kappa': 3,
                    'kind': 'partner_pair',
                    'seed_twoM': 15,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -15}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 15}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg',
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
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 11,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg',
                    'kappa': 3,
                    'kind': 'partner_pair',
                    'seed_twoM': 17,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -17}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 17}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg',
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
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 9,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 1,
                    'irrep': '1E_7/2,g',
                    'irrep_id': '1E7hg',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_sign': Rational(1,1),
                    'seed_twoM': 7,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(1,1), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'dim': 1,
                    'irrep': '2E_7/2,g',
                    'irrep_id': '2E7hg',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_sign': Rational(-1,1),
                    'seed_twoM': 7,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(-1,1), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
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
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 13,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
                    'kappa': 3,
                    'kind': 'partner_pair',
                    'seed_twoM': 15,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -15}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 15}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg',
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
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 11,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg',
                    'kappa': 3,
                    'kind': 'partner_pair',
                    'seed_twoM': 17,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -17}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 17}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg',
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
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 9,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg',
                    'kappa': 3,
                    'kind': 'partner_pair',
                    'seed_twoM': 19,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -19}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 19}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 1,
                    'irrep': '1E_7/2,g',
                    'irrep_id': '1E7hg',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_sign': Rational(-1,1),
                    'seed_twoM': 7,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(-1,1), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'dim': 1,
                    'irrep': '2E_7/2,g',
                    'irrep_id': '2E7hg',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_sign': Rational(1,1),
                    'seed_twoM': 7,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(1,1), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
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
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 13,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg',
                    'kappa': 3,
                    'kind': 'partner_pair',
                    'seed_twoM': 15,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -15}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 15}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg',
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
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 11,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg',
                    'kappa': 3,
                    'kind': 'partner_pair',
                    'seed_twoM': 17,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -17}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 17}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg',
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
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_twoM': 9,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 2,
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg',
                    'kappa': 3,
                    'kind': 'partner_pair',
                    'seed_twoM': 19,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -19}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 19}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'dim': 1,
                    'irrep': '1E_7/2,g',
                    'irrep_id': '1E7hg',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_sign': Rational(1,1),
                    'seed_twoM': 7,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(1,1), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'dim': 1,
                    'irrep': '1E_7/2,g',
                    'irrep_id': '1E7hg',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_sign': Rational(1,1),
                    'seed_twoM': 21,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 21}, {'e': Rational(1,1), 'twoM': -21}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'dim': 1,
                    'irrep': '2E_7/2,g',
                    'irrep_id': '2E7hg',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_sign': Rational(-1,1),
                    'seed_twoM': 7,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(-1,1), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'dim': 1,
                    'irrep': '2E_7/2,g',
                    'irrep_id': '2E7hg',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_sign': Rational(-1,1),
                    'seed_twoM': 21,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': Rational(-1,1), 'twoM': 21}, {'e': Rational(1,1), 'twoM': -21}],
                            'mu': 1
                        }
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'generating_function': {
            'denominator': [2, 14],
            'numerators': [
                {
                    'coefficients': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': 'E_1/2,g',
                    'irrep_id': 'E1hg'
                },
                {
                    'coefficients': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': 'E_3/2,g',
                    'irrep_id': 'E3hg'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 1, 0, 0, 0, 1],
                    'irrep': 'E_5/2,g',
                    'irrep_id': 'E5hg'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': '1E_7/2,g',
                    'irrep_id': '1E7hg'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': '2E_7/2,g',
                    'irrep_id': '2E7hg'
                },
                {'coefficients': [], 'irrep': 'E_1/2,u', 'irrep_id': 'E1hu'},
                {'coefficients': [], 'irrep': 'E_3/2,u', 'irrep_id': 'E3hu'},
                {'coefficients': [], 'irrep': 'E_5/2,u', 'irrep_id': 'E5hu'},
                {'coefficients': [], 'irrep': '1E_7/2,u', 'irrep_id': '1E7hu'},
                {'coefficients': [], 'irrep': '2E_7/2,u', 'irrep_id': '2E7hu'}
            ]
        },
        'integer_J': 'rotation/D7d#/subduction_basis',
        'status': 'closed-form'
    },
    'subduction_embeddings': {
        'alternative_table_count': 6,
        'count': 16,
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
                        'irrep': 'E1hg',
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
                        'irrep': 'E3hg',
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
                        'irrep': 'E5hg',
                        'terms': [{'irrep': 'A1h', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hg',
                        'terms': [{'irrep': 'A1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hg',
                        'terms': [{'irrep': 'A1h', 'multiplicity': 1}]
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
                        'irrep': 'E1hu',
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
                        'irrep': 'E3hu',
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
                        'irrep': 'E5hu',
                        'terms': [{'irrep': 'A1h', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hu',
                        'terms': [{'irrep': 'A1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hu',
                        'terms': [{'irrep': 'A1h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C1', 'index': 28, 'order': 2, 'symbol': '2C_1'},
                'transversal': [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54],
                'vector_subduction': 'rotation/D7d#/subduction_embeddings/embeddings/0/subduction'
            },
            {
                'class_size': 1,
                'elements': [0, 28],
                'id': 'n02',
                'monomorphism': {
                    'count': 1,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 28],
                    'setting': [
                        {'g_class': 'i', 'g_index': 28, 'g_symbol': 'i', 'h_index': 1, 'h_symbol': 'i'}
                    ]
                },
                'normal': True,
                'normalizer_order': 56,
                'preimage_node': 'n05',
                'subgroup': {'double_class': 'S2', 'index': 28, 'order': 2, 'symbol': 'S_2'},
                'transversal': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27]
            },
            {
                'class_size': 1,
                'elements': [0, 29],
                'id': 'n03',
                'monomorphism': {
                    'count': 1,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 29],
                    'setting': [
                        {'g_class': 'bi', 'g_index': 29, 'g_symbol': 'bar i', 'h_index': 1, 'h_symbol': 'i'}
                    ]
                },
                'normal': True,
                'normalizer_order': 56,
                'preimage_node': 'n05',
                'subgroup': {'double_class': 'S2b', 'index': 28, 'order': 2, 'symbol': 'S_2b'},
                'transversal': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27]
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 1, 15, 14],
                        'setting': [
                            {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                            {
                                'g_class': 'bC2',
                                'g_index': 15,
                                'g_symbol': 'bar C_2',
                                'h_index': 2,
                                'h_symbol': 'C_2'
                            }
                        ],
                        'subduction': [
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
                                'irrep': 'E1hg',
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
                                'irrep': 'E3hg',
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
                                'irrep': 'E5hg',
                                'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E1h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E7hg',
                                'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E1h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E7hg',
                                'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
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
                                'irrep': 'E1hu',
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
                                'irrep': 'E3hu',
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
                                'irrep': 'E5hu',
                                'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E1h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E7hu',
                                'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E1h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E7hu',
                                'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
                            }
                        ],
                        'vector_subduction': 'rotation/D7d#/subduction_embeddings/embeddings/1/subduction'
                    }
                ],
                'class_size': 7,
                'elements': [0, 1, 14, 15],
                'id': 'n04',
                'monomorphism': {
                    'count': 2,
                    'determined': False,
                    'distinct_subductions': 2,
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
                        'irrep': 'E1hg',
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
                        'irrep': 'E3hg',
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
                        'irrep': 'E5hg',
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
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hg',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hg',
                        'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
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
                        'irrep': 'E1hu',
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
                        'irrep': 'E3hu',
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
                        'irrep': 'E5hu',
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
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hu',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hu',
                        'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C2', 'index': 14, 'order': 4, 'symbol': '2C_2'},
                'transversal': [0, 2, 4, 6, 8, 10, 12, 28, 30, 32, 34, 36, 38, 40],
                'vector_subduction': 'rotation/D7d#/subduction_embeddings/embeddings/1/subduction'
            },
            {
                'class_size': 1,
                'elements': [0, 1, 28, 29],
                'id': 'n05',
                'monomorphism': {
                    'count': 1,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 28, 29],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {'g_class': 'i', 'g_index': 28, 'g_symbol': 'i', 'h_index': 2, 'h_symbol': 'i'}
                    ]
                },
                'normal': True,
                'normalizer_order': 56,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1hg',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1hg',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1hg',
                        'terms': [{'irrep': 'A1hg', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1hg',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1hg',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3hg',
                        'terms': [{'irrep': 'A1hg', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1hg',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1hg',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5hg',
                        'terms': [{'irrep': 'A1hg', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1hg',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hg',
                        'terms': [{'irrep': 'A1hg', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1hg',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hg',
                        'terms': [{'irrep': 'A1hg', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1hu',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1hu',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1hu',
                        'terms': [{'irrep': 'A1hu', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1hu',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1hu',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3hu',
                        'terms': [{'irrep': 'A1hu', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1hu',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1hu',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5hu',
                        'terms': [{'irrep': 'A1hu', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1hu',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hu',
                        'terms': [{'irrep': 'A1hu', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1hu',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hu',
                        'terms': [{'irrep': 'A1hu', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2S2', 'index': 14, 'order': 4, 'symbol': '2S_2'},
                'transversal': [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26],
                'vector_subduction': 'rotation/D7d#/subduction_embeddings/embeddings/2/subduction'
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 1, 43, 42],
                        'setting': [
                            {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                            {
                                'g_class': 'bsd',
                                'g_index': 43,
                                'g_symbol': 'bar sigma_d',
                                'h_index': 2,
                                'h_symbol': 'sigma_v'
                            }
                        ],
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
                                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,7))), 'i': 2}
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
                                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,7))), 'i': 2}
                                                ]
                                            }
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E1hg',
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
                                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,7))), 'i': 2}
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
                                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,7))), 'i': 2}
                                                ]
                                            }
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E3hg',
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
                                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(4,7))), 'i': 2}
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
                                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(4,7))), 'i': 2}
                                                ]
                                            }
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E5hg',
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
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E7hg',
                                'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E1h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E7hg',
                                'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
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
                                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,7))), 'i': 2}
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
                                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,7))), 'i': 2}
                                                ]
                                            }
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E1hu',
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
                                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,7))), 'i': 2}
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
                                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,7))), 'i': 2}
                                                ]
                                            }
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E3hu',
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
                                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(4,7))), 'i': 2}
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
                                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(4,7))), 'i': 2}
                                                ]
                                            }
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E5hu',
                                'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E1h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E7hu',
                                'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E1h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E7hu',
                                'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
                            }
                        ],
                        'vector_subduction': 'rotation/D7d#/subduction_embeddings/embeddings/3/subduction'
                    }
                ],
                'class_size': 7,
                'elements': [0, 1, 42, 43],
                'id': 'n06',
                'monomorphism': {
                    'count': 2,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 42, 43],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {
                            'g_class': 'sd',
                            'g_index': 42,
                            'g_symbol': 'sigma_d',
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
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,7))), 'i': 2}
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
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,7))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1hg',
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
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,7))), 'i': 2}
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
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,7))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3hg',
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
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(4,7))), 'i': 2}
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
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(4,7))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5hg',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}, {'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hg',
                        'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hg',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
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
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,7))), 'i': 2}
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
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,7))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1hu',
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
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,7))), 'i': 2}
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
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,7))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3hu',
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
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(4,7))), 'i': 2}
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
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(4,7))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5hu',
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
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hu',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hu',
                        'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C1v', 'index': 14, 'order': 4, 'symbol': '2C_1v'},
                'transversal': [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26],
                'vector_subduction': 'rotation/D7d#/subduction_embeddings/embeddings/3/subduction'
            },
            {
                'class_size': 1,
                'elements': [0, 3, 5, 6, 8, 11, 13],
                'id': 'n07',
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
                'preimage_node': 'n09',
                'subgroup': {'double_class': 'C7', 'index': 8, 'order': 7, 'symbol': 'C_7'},
                'transversal': [0, 1, 14, 15, 28, 29, 42, 43]
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 1, 15, 14, 28, 29, 48, 49],
                        'setting': [
                            {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                            {
                                'g_class': 'bC2',
                                'g_index': 15,
                                'g_symbol': 'bar C_2',
                                'h_index': 2,
                                'h_symbol': 'C_2'
                            },
                            {'g_class': 'i', 'g_index': 28, 'g_symbol': 'i', 'h_index': 4, 'h_symbol': 'i'}
                        ],
                        'subduction': [
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': '1E1hg',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': '2E1hg',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E1hg',
                                'terms': [{'irrep': '1E1hg', 'multiplicity': 1}, {'irrep': '2E1hg', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': '1E1hg',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': '2E1hg',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E3hg',
                                'terms': [{'irrep': '1E1hg', 'multiplicity': 1}, {'irrep': '2E1hg', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': '1E1hg',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': '2E1hg',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E5hg',
                                'terms': [{'irrep': '1E1hg', 'multiplicity': 1}, {'irrep': '2E1hg', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E1hg',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E7hg',
                                'terms': [{'irrep': '2E1hg', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E1hg',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E7hg',
                                'terms': [{'irrep': '1E1hg', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': '1E1hu',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': '2E1hu',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E1hu',
                                'terms': [{'irrep': '1E1hu', 'multiplicity': 1}, {'irrep': '2E1hu', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': '1E1hu',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': '2E1hu',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E3hu',
                                'terms': [{'irrep': '1E1hu', 'multiplicity': 1}, {'irrep': '2E1hu', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': '1E1hu',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': '2E1hu',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E5hu',
                                'terms': [{'irrep': '1E1hu', 'multiplicity': 1}, {'irrep': '2E1hu', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E1hu',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E7hu',
                                'terms': [{'irrep': '2E1hu', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E1hu',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E7hu',
                                'terms': [{'irrep': '1E1hu', 'multiplicity': 1}]
                            }
                        ],
                        'vector_subduction': 'rotation/D7d#/subduction_embeddings/embeddings/4/subduction'
                    }
                ],
                'class_size': 7,
                'elements': [0, 1, 14, 15, 28, 29, 48, 49],
                'id': 'n08',
                'monomorphism': {
                    'count': 2,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 14, 15, 28, 29, 49, 48],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {'g_class': 'C2', 'g_index': 14, 'g_symbol': 'C_2', 'h_index': 2, 'h_symbol': 'C_2'},
                        {'g_class': 'i', 'g_index': 28, 'g_symbol': 'i', 'h_index': 4, 'h_symbol': 'i'}
                    ]
                },
                'normal': False,
                'normalizer_order': 8,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1hg',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1hg',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1hg',
                        'terms': [{'irrep': '1E1hg', 'multiplicity': 1}, {'irrep': '2E1hg', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1hg',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1hg',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3hg',
                        'terms': [{'irrep': '1E1hg', 'multiplicity': 1}, {'irrep': '2E1hg', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1hg',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1hg',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5hg',
                        'terms': [{'irrep': '1E1hg', 'multiplicity': 1}, {'irrep': '2E1hg', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E1hg',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hg',
                        'terms': [{'irrep': '1E1hg', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1hg',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hg',
                        'terms': [{'irrep': '2E1hg', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1hu',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1hu',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1hu',
                        'terms': [{'irrep': '1E1hu', 'multiplicity': 1}, {'irrep': '2E1hu', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1hu',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1hu',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3hu',
                        'terms': [{'irrep': '1E1hu', 'multiplicity': 1}, {'irrep': '2E1hu', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1hu',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1hu',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5hu',
                        'terms': [{'irrep': '1E1hu', 'multiplicity': 1}, {'irrep': '2E1hu', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E1hu',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hu',
                        'terms': [{'irrep': '1E1hu', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1hu',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hu',
                        'terms': [{'irrep': '2E1hu', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C2h', 'index': 7, 'order': 8, 'symbol': '2C_2h'},
                'transversal': [0, 2, 4, 6, 8, 10, 12],
                'vector_subduction': 'rotation/D7d#/subduction_embeddings/embeddings/4/subduction'
            },
            {
                'class_size': 1,
                'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
                'id': 'n09',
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
                        'irrep': 'E1hg',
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
                        'irrep': 'E3hg',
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
                        'irrep': 'E5hg',
                        'terms': [{'irrep': '1E5h', 'multiplicity': 1}, {'irrep': '2E5h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A7h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hg',
                        'terms': [{'irrep': 'A7h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A7h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hg',
                        'terms': [{'irrep': 'A7h', 'multiplicity': 1}]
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
                        'irrep': 'E1hu',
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
                        'irrep': 'E3hu',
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
                        'irrep': 'E5hu',
                        'terms': [{'irrep': '1E5h', 'multiplicity': 1}, {'irrep': '2E5h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A7h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hu',
                        'terms': [{'irrep': 'A7h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A7h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hu',
                        'terms': [{'irrep': 'A7h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C7', 'index': 4, 'order': 14, 'symbol': '2C_7'},
                'transversal': [0, 14, 28, 42],
                'vector_subduction': 'rotation/D7d#/subduction_embeddings/embeddings/5/subduction'
            },
            {
                'class_size': 1,
                'elements': [0, 3, 5, 6, 8, 11, 13, 28, 31, 33, 34, 36, 39, 41],
                'id': 'n10',
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 3, 6, 11, 13, 8, 5, 28, 31, 34, 39, 41, 36, 33],
                    'setting': [
                        {
                            'g_class': 'bC7',
                            'g_index': 3,
                            'g_symbol': 'bar C_7',
                            'h_index': 1,
                            'h_symbol': 'C_7'
                        },
                        {'g_class': 'i', 'g_index': 28, 'g_symbol': 'i', 'h_index': 7, 'h_symbol': 'i'}
                    ]
                },
                'normal': True,
                'normalizer_order': 56,
                'preimage_node': 'n13',
                'subgroup': {'double_class': 'S14', 'index': 4, 'order': 14, 'symbol': 'S_14'},
                'transversal': [0, 1, 14, 15]
            },
            {
                'class_size': 1,
                'elements': [0, 3, 5, 6, 8, 11, 13, 29, 30, 32, 35, 37, 38, 40],
                'id': 'n11',
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 3, 6, 11, 13, 8, 5, 29, 30, 35, 38, 40, 37, 32],
                    'setting': [
                        {
                            'g_class': 'bC7',
                            'g_index': 3,
                            'g_symbol': 'bar C_7',
                            'h_index': 1,
                            'h_symbol': 'C_7'
                        },
                        {'g_class': 'bi', 'g_index': 29, 'g_symbol': 'bar i', 'h_index': 7, 'h_symbol': 'i'}
                    ]
                },
                'normal': True,
                'normalizer_order': 56,
                'preimage_node': 'n13',
                'subgroup': {'double_class': 'S14b', 'index': 4, 'order': 14, 'symbol': 'S_14b'},
                'transversal': [0, 1, 14, 15]
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 14, 17, 16, 19, 18, 21, 20, 23, 22, 25, 24, 27, 26],
                        'setting': [
                            {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                            {'g_class': 'C7', 'g_index': 2, 'g_symbol': 'C_7', 'h_index': 2, 'h_symbol': 'C_7'},
                            {
                                'g_class': 'bC2',
                                'g_index': 15,
                                'g_symbol': 'bar C_2',
                                'h_index': 14,
                                'h_symbol': 'C_2'
                            }
                        ],
                        'subduction': [
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1h',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E1hg',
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
                                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E3hg',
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
                                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E5hg',
                                'terms': [{'irrep': 'E5h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E7h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E7hg',
                                'terms': [{'irrep': '2E7h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E7h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E7hg',
                                'terms': [{'irrep': '1E7h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1h',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E1hu',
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
                                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E3hu',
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
                                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E5hu',
                                'terms': [{'irrep': 'E5h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E7h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E7hu',
                                'terms': [{'irrep': '2E7h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E7h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E7hu',
                                'terms': [{'irrep': '1E7h', 'multiplicity': 1}]
                            }
                        ],
                        'vector_subduction': 'rotation/D7d#/subduction_embeddings/embeddings/6/subduction'
                    }
                ],
                'class_size': 1,
                'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27],
                'id': 'n12',
                'monomorphism': {
                    'count': 28,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27],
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
                        'irrep': 'E1hg',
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
                        'irrep': 'E3hg',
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
                        'irrep': 'E5hg',
                        'terms': [{'irrep': 'E5h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E7h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hg',
                        'terms': [{'irrep': '1E7h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E7h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hg',
                        'terms': [{'irrep': '2E7h', 'multiplicity': 1}]
                    },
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
                        'irrep': 'E1hu',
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
                        'irrep': 'E3hu',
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
                        'irrep': 'E5hu',
                        'terms': [{'irrep': 'E5h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E7h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hu',
                        'terms': [{'irrep': '1E7h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E7h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hu',
                        'terms': [{'irrep': '2E7h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2D7', 'index': 2, 'order': 28, 'symbol': '2D_7'},
                'transversal': [0, 28],
                'vector_subduction': 'rotation/D7d#/subduction_embeddings/embeddings/6/subduction'
            },
            {
                'class_size': 1,
                'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41],
                'id': 'n13',
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 6, 7, 10, 11, 12, 13, 8, 9, 4, 5, 28, 29, 30, 31, 34, 35, 38, 39, 40, 41, 36, 37, 32, 33],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {'g_class': 'C7', 'g_index': 2, 'g_symbol': 'C_7', 'h_index': 2, 'h_symbol': 'C_7'},
                        {'g_class': 'i', 'g_index': 28, 'g_symbol': 'i', 'h_index': 14, 'h_symbol': 'i'}
                    ]
                },
                'normal': True,
                'normalizer_order': 56,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E1hg',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1hg',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1hg',
                        'terms': [{'irrep': '1E1hg', 'multiplicity': 1}, {'irrep': '2E1hg', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E3hg',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E3hg',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3hg',
                        'terms': [{'irrep': '1E3hg', 'multiplicity': 1}, {'irrep': '2E3hg', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E5hg',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E5hg',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5hg',
                        'terms': [{'irrep': '1E5hg', 'multiplicity': 1}, {'irrep': '2E5hg', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A7hg',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hg',
                        'terms': [{'irrep': 'A7hg', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A7hg',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hg',
                        'terms': [{'irrep': 'A7hg', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E1hu',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1hu',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1hu',
                        'terms': [{'irrep': '1E1hu', 'multiplicity': 1}, {'irrep': '2E1hu', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E3hu',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E3hu',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3hu',
                        'terms': [{'irrep': '1E3hu', 'multiplicity': 1}, {'irrep': '2E3hu', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E5hu',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E5hu',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5hu',
                        'terms': [{'irrep': '1E5hu', 'multiplicity': 1}, {'irrep': '2E5hu', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A7hu',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hu',
                        'terms': [{'irrep': 'A7hu', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A7hu',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hu',
                        'terms': [{'irrep': 'A7hu', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2S14', 'index': 2, 'order': 28, 'symbol': '2S_14'},
                'transversal': [0, 14],
                'vector_subduction': 'rotation/D7d#/subduction_embeddings/embeddings/7/subduction'
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 43, 42, 45, 44, 47, 46, 49, 48, 51, 50, 53, 52, 55, 54],
                        'setting': [
                            {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                            {'g_class': 'C7', 'g_index': 2, 'g_symbol': 'C_7', 'h_index': 2, 'h_symbol': 'C_7'},
                            {
                                'g_class': 'bsd',
                                'g_index': 43,
                                'g_symbol': 'bar sigma_d',
                                'h_index': 14,
                                'h_symbol': 'sigma_v'
                            }
                        ],
                        'subduction': [
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1h',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                            {
                                                'mu': 2,
                                                'terms': [
                                                    {
                                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                                                        'i': 2
                                                    }
                                                ]
                                            }
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E1hg',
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
                                            {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,28))), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E3hg',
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
                                            {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(9,28))), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E5hg',
                                'terms': [{'irrep': 'E5h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E7h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E7hg',
                                'terms': [{'irrep': '1E7h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E7h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E7hg',
                                'terms': [{'irrep': '2E7h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1h',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                            {
                                                'mu': 2,
                                                'terms': [
                                                    {
                                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                                                        'i': 2
                                                    }
                                                ]
                                            }
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E1hu',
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
                                            {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(11,28))), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E3hu',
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
                                            {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(9,28))), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E5hu',
                                'terms': [{'irrep': 'E5h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E7h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E7hu',
                                'terms': [{'irrep': '2E7h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E7h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E7hu',
                                'terms': [{'irrep': '1E7h', 'multiplicity': 1}]
                            }
                        ],
                        'vector_subduction': 'rotation/D7d#/subduction_embeddings/embeddings/8/subduction'
                    }
                ],
                'class_size': 1,
                'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55],
                'id': 'n14',
                'monomorphism': {
                    'count': 28,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {'g_class': 'C7', 'g_index': 2, 'g_symbol': 'C_7', 'h_index': 2, 'h_symbol': 'C_7'},
                        {
                            'g_class': 'sd',
                            'g_index': 42,
                            'g_symbol': 'sigma_d',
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
                                    {
                                        'mu': 2,
                                        'terms': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                                                'i': 2
                                            }
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1hg',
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
                                    {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(11,28))), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3hg',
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
                                    {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(9,28))), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5hg',
                        'terms': [{'irrep': 'E5h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E7h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hg',
                        'terms': [{'irrep': '2E7h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E7h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hg',
                        'terms': [{'irrep': '1E7h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E1h',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {
                                        'mu': 2,
                                        'terms': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                                                'i': 2
                                            }
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1hu',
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
                                    {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,28))), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3hu',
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
                                    {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(9,28))), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5hu',
                        'terms': [{'irrep': 'E5h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E7h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hu',
                        'terms': [{'irrep': '1E7h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E7h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hu',
                        'terms': [{'irrep': '2E7h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C7v', 'index': 2, 'order': 28, 'symbol': '2C_7v'},
                'transversal': [0, 14],
                'vector_subduction': 'rotation/D7d#/subduction_embeddings/embeddings/8/subduction'
            },
            {
                'alternative_settings': [
                    {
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
                        'setting': [
                            {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                            {'g_class': 'C7', 'g_index': 2, 'g_symbol': 'C_7', 'h_index': 2, 'h_symbol': 'C_7'},
                            {
                                'g_class': 'bC2',
                                'g_index': 15,
                                'g_symbol': 'bar C_2',
                                'h_index': 14,
                                'h_symbol': 'C_2'
                            },
                            {'g_class': 'i', 'g_index': 28, 'g_symbol': 'i', 'h_index': 28, 'h_symbol': 'i'}
                        ],
                        'subduction': [
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1hg',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E1hg',
                                'terms': [{'irrep': 'E1hg', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E3hg',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E3hg',
                                'terms': [{'irrep': 'E3hg', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E5hg',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E5hg',
                                'terms': [{'irrep': 'E5hg', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E7hg',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E7hg',
                                'terms': [{'irrep': '2E7hg', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E7hg',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E7hg',
                                'terms': [{'irrep': '1E7hg', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1hu',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E1hu',
                                'terms': [{'irrep': 'E1hu', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E3hu',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E3hu',
                                'terms': [{'irrep': 'E3hu', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E5hu',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E5hu',
                                'terms': [{'irrep': 'E5hu', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E7hu',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E7hu',
                                'terms': [{'irrep': '2E7hu', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E7hu',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E7hu',
                                'terms': [{'irrep': '1E7hu', 'multiplicity': 1}]
                            }
                        ],
                        'vector_subduction': 'rotation/D7d#/subduction_embeddings/embeddings/9/subduction'
                    }
                ],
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
                'id': 'n15',
                'monomorphism': {
                    'count': 28,
                    'determined': False,
                    'distinct_subductions': 2,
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
                        {'g_class': 'i', 'g_index': 28, 'g_symbol': 'i', 'h_index': 28, 'h_symbol': 'i'}
                    ]
                },
                'normal': True,
                'normalizer_order': 56,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E1hg',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1hg',
                        'terms': [{'irrep': 'E1hg', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E3hg',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3hg',
                        'terms': [{'irrep': 'E3hg', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E5hg',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5hg',
                        'terms': [{'irrep': 'E5hg', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E7hg',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hg',
                        'terms': [{'irrep': '1E7hg', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E7hg',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hg',
                        'terms': [{'irrep': '2E7hg', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E1hu',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1hu',
                        'terms': [{'irrep': 'E1hu', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E3hu',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3hu',
                        'terms': [{'irrep': 'E3hu', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E5hu',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5hu',
                        'terms': [{'irrep': 'E5hu', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E7hu',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E7hu',
                        'terms': [{'irrep': '1E7hu', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E7hu',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E7hu',
                        'terms': [{'irrep': '2E7hu', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2D7d', 'index': 1, 'order': 56, 'symbol': '2D_7d'},
                'transversal': [0],
                'vector_subduction': 'rotation/D7d#/subduction_embeddings/embeddings/9/subduction'
            }
        ],
        'embeddings_with_alternative_settings': 6
    },
    'subduction_parent': {
        'domain': 'half-integer J',
        'embedding': {'id': '2D_7d/standard'},
        'integer_J': 'rotation/D7d#/subduction_o3',
        'parities': {
            'g': {
                'increment': {
                    '1E7hg': 1,
                    '1E7hu': 0,
                    '2E7hg': 1,
                    '2E7hu': 0,
                    'E1hg': 2,
                    'E1hu': 0,
                    'E3hg': 2,
                    'E3hu': 0,
                    'E5hg': 2,
                    'E5hu': 0
                },
                'residues': [
                    {
                        '1E7hg': 0,
                        '1E7hu': 0,
                        '2E7hg': 0,
                        '2E7hu': 0,
                        'E1hg': 1,
                        'E1hu': 0,
                        'E3hg': 0,
                        'E3hu': 0,
                        'E5hg': 0,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 0,
                        '2E7hg': 0,
                        '2E7hu': 0,
                        'E1hg': 1,
                        'E1hu': 0,
                        'E3hg': 1,
                        'E3hu': 0,
                        'E5hg': 0,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 0,
                        '2E7hg': 0,
                        '2E7hu': 0,
                        'E1hg': 1,
                        'E1hu': 0,
                        'E3hg': 1,
                        'E3hu': 0,
                        'E5hg': 1,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 1,
                        '1E7hu': 0,
                        '2E7hg': 1,
                        '2E7hu': 0,
                        'E1hg': 1,
                        'E1hu': 0,
                        'E3hg': 1,
                        'E3hu': 0,
                        'E5hg': 1,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 1,
                        '1E7hu': 0,
                        '2E7hg': 1,
                        '2E7hu': 0,
                        'E1hg': 1,
                        'E1hu': 0,
                        'E3hg': 1,
                        'E3hu': 0,
                        'E5hg': 2,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 1,
                        '1E7hu': 0,
                        '2E7hg': 1,
                        '2E7hu': 0,
                        'E1hg': 1,
                        'E1hu': 0,
                        'E3hg': 2,
                        'E3hu': 0,
                        'E5hg': 2,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 1,
                        '1E7hu': 0,
                        '2E7hg': 1,
                        '2E7hu': 0,
                        'E1hg': 2,
                        'E1hu': 0,
                        'E3hg': 2,
                        'E3hu': 0,
                        'E5hg': 2,
                        'E5hu': 0
                    }
                ],
                'table': [
                    {
                        '1E7hg': 0,
                        '1E7hu': 0,
                        '2E7hg': 0,
                        '2E7hu': 0,
                        'E1hg': 1,
                        'E1hu': 0,
                        'E3hg': 0,
                        'E3hu': 0,
                        'E5hg': 0,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 0,
                        '2E7hg': 0,
                        '2E7hu': 0,
                        'E1hg': 1,
                        'E1hu': 0,
                        'E3hg': 1,
                        'E3hu': 0,
                        'E5hg': 0,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 0,
                        '2E7hg': 0,
                        '2E7hu': 0,
                        'E1hg': 1,
                        'E1hu': 0,
                        'E3hg': 1,
                        'E3hu': 0,
                        'E5hg': 1,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 1,
                        '1E7hu': 0,
                        '2E7hg': 1,
                        '2E7hu': 0,
                        'E1hg': 1,
                        'E1hu': 0,
                        'E3hg': 1,
                        'E3hu': 0,
                        'E5hg': 1,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 1,
                        '1E7hu': 0,
                        '2E7hg': 1,
                        '2E7hu': 0,
                        'E1hg': 1,
                        'E1hu': 0,
                        'E3hg': 1,
                        'E3hu': 0,
                        'E5hg': 2,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 1,
                        '1E7hu': 0,
                        '2E7hg': 1,
                        '2E7hu': 0,
                        'E1hg': 1,
                        'E1hu': 0,
                        'E3hg': 2,
                        'E3hu': 0,
                        'E5hg': 2,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 1,
                        '1E7hu': 0,
                        '2E7hg': 1,
                        '2E7hu': 0,
                        'E1hg': 2,
                        'E1hu': 0,
                        'E3hg': 2,
                        'E3hu': 0,
                        'E5hg': 2,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 1,
                        '1E7hu': 0,
                        '2E7hg': 1,
                        '2E7hu': 0,
                        'E1hg': 3,
                        'E1hu': 0,
                        'E3hg': 2,
                        'E3hu': 0,
                        'E5hg': 2,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 1,
                        '1E7hu': 0,
                        '2E7hg': 1,
                        '2E7hu': 0,
                        'E1hg': 3,
                        'E1hu': 0,
                        'E3hg': 3,
                        'E3hu': 0,
                        'E5hg': 2,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 1,
                        '1E7hu': 0,
                        '2E7hg': 1,
                        '2E7hu': 0,
                        'E1hg': 3,
                        'E1hu': 0,
                        'E3hg': 3,
                        'E3hu': 0,
                        'E5hg': 3,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 2,
                        '1E7hu': 0,
                        '2E7hg': 2,
                        '2E7hu': 0,
                        'E1hg': 3,
                        'E1hu': 0,
                        'E3hg': 3,
                        'E3hu': 0,
                        'E5hg': 3,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 2,
                        '1E7hu': 0,
                        '2E7hg': 2,
                        '2E7hu': 0,
                        'E1hg': 3,
                        'E1hu': 0,
                        'E3hg': 3,
                        'E3hu': 0,
                        'E5hg': 4,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 2,
                        '1E7hu': 0,
                        '2E7hg': 2,
                        '2E7hu': 0,
                        'E1hg': 3,
                        'E1hu': 0,
                        'E3hg': 4,
                        'E3hu': 0,
                        'E5hg': 4,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 2,
                        '1E7hu': 0,
                        '2E7hg': 2,
                        '2E7hu': 0,
                        'E1hg': 4,
                        'E1hu': 0,
                        'E3hg': 4,
                        'E3hu': 0,
                        'E5hg': 4,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 2,
                        '1E7hu': 0,
                        '2E7hg': 2,
                        '2E7hu': 0,
                        'E1hg': 5,
                        'E1hu': 0,
                        'E3hg': 4,
                        'E3hu': 0,
                        'E5hg': 4,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 2,
                        '1E7hu': 0,
                        '2E7hg': 2,
                        '2E7hu': 0,
                        'E1hg': 5,
                        'E1hu': 0,
                        'E3hg': 5,
                        'E3hu': 0,
                        'E5hg': 4,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 2,
                        '1E7hu': 0,
                        '2E7hg': 2,
                        '2E7hu': 0,
                        'E1hg': 5,
                        'E1hu': 0,
                        'E3hg': 5,
                        'E3hu': 0,
                        'E5hg': 5,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 3,
                        '1E7hu': 0,
                        '2E7hg': 3,
                        '2E7hu': 0,
                        'E1hg': 5,
                        'E1hu': 0,
                        'E3hg': 5,
                        'E3hu': 0,
                        'E5hg': 5,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 3,
                        '1E7hu': 0,
                        '2E7hg': 3,
                        '2E7hu': 0,
                        'E1hg': 5,
                        'E1hu': 0,
                        'E3hg': 5,
                        'E3hu': 0,
                        'E5hg': 6,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 3,
                        '1E7hu': 0,
                        '2E7hg': 3,
                        '2E7hu': 0,
                        'E1hg': 5,
                        'E1hu': 0,
                        'E3hg': 6,
                        'E3hu': 0,
                        'E5hg': 6,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 3,
                        '1E7hu': 0,
                        '2E7hg': 3,
                        '2E7hu': 0,
                        'E1hg': 6,
                        'E1hu': 0,
                        'E3hg': 6,
                        'E3hu': 0,
                        'E5hg': 6,
                        'E5hu': 0
                    }
                ]
            },
            'u': {
                'increment': {
                    '1E7hg': 0,
                    '1E7hu': 1,
                    '2E7hg': 0,
                    '2E7hu': 1,
                    'E1hg': 0,
                    'E1hu': 2,
                    'E3hg': 0,
                    'E3hu': 2,
                    'E5hg': 0,
                    'E5hu': 2
                },
                'residues': [
                    {
                        '1E7hg': 0,
                        '1E7hu': 0,
                        '2E7hg': 0,
                        '2E7hu': 0,
                        'E1hg': 0,
                        'E1hu': 1,
                        'E3hg': 0,
                        'E3hu': 0,
                        'E5hg': 0,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 0,
                        '2E7hg': 0,
                        '2E7hu': 0,
                        'E1hg': 0,
                        'E1hu': 1,
                        'E3hg': 0,
                        'E3hu': 1,
                        'E5hg': 0,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 0,
                        '2E7hg': 0,
                        '2E7hu': 0,
                        'E1hg': 0,
                        'E1hu': 1,
                        'E3hg': 0,
                        'E3hu': 1,
                        'E5hg': 0,
                        'E5hu': 1
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 1,
                        '2E7hg': 0,
                        '2E7hu': 1,
                        'E1hg': 0,
                        'E1hu': 1,
                        'E3hg': 0,
                        'E3hu': 1,
                        'E5hg': 0,
                        'E5hu': 1
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 1,
                        '2E7hg': 0,
                        '2E7hu': 1,
                        'E1hg': 0,
                        'E1hu': 1,
                        'E3hg': 0,
                        'E3hu': 1,
                        'E5hg': 0,
                        'E5hu': 2
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 1,
                        '2E7hg': 0,
                        '2E7hu': 1,
                        'E1hg': 0,
                        'E1hu': 1,
                        'E3hg': 0,
                        'E3hu': 2,
                        'E5hg': 0,
                        'E5hu': 2
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 1,
                        '2E7hg': 0,
                        '2E7hu': 1,
                        'E1hg': 0,
                        'E1hu': 2,
                        'E3hg': 0,
                        'E3hu': 2,
                        'E5hg': 0,
                        'E5hu': 2
                    }
                ],
                'table': [
                    {
                        '1E7hg': 0,
                        '1E7hu': 0,
                        '2E7hg': 0,
                        '2E7hu': 0,
                        'E1hg': 0,
                        'E1hu': 1,
                        'E3hg': 0,
                        'E3hu': 0,
                        'E5hg': 0,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 0,
                        '2E7hg': 0,
                        '2E7hu': 0,
                        'E1hg': 0,
                        'E1hu': 1,
                        'E3hg': 0,
                        'E3hu': 1,
                        'E5hg': 0,
                        'E5hu': 0
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 0,
                        '2E7hg': 0,
                        '2E7hu': 0,
                        'E1hg': 0,
                        'E1hu': 1,
                        'E3hg': 0,
                        'E3hu': 1,
                        'E5hg': 0,
                        'E5hu': 1
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 1,
                        '2E7hg': 0,
                        '2E7hu': 1,
                        'E1hg': 0,
                        'E1hu': 1,
                        'E3hg': 0,
                        'E3hu': 1,
                        'E5hg': 0,
                        'E5hu': 1
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 1,
                        '2E7hg': 0,
                        '2E7hu': 1,
                        'E1hg': 0,
                        'E1hu': 1,
                        'E3hg': 0,
                        'E3hu': 1,
                        'E5hg': 0,
                        'E5hu': 2
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 1,
                        '2E7hg': 0,
                        '2E7hu': 1,
                        'E1hg': 0,
                        'E1hu': 1,
                        'E3hg': 0,
                        'E3hu': 2,
                        'E5hg': 0,
                        'E5hu': 2
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 1,
                        '2E7hg': 0,
                        '2E7hu': 1,
                        'E1hg': 0,
                        'E1hu': 2,
                        'E3hg': 0,
                        'E3hu': 2,
                        'E5hg': 0,
                        'E5hu': 2
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 1,
                        '2E7hg': 0,
                        '2E7hu': 1,
                        'E1hg': 0,
                        'E1hu': 3,
                        'E3hg': 0,
                        'E3hu': 2,
                        'E5hg': 0,
                        'E5hu': 2
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 1,
                        '2E7hg': 0,
                        '2E7hu': 1,
                        'E1hg': 0,
                        'E1hu': 3,
                        'E3hg': 0,
                        'E3hu': 3,
                        'E5hg': 0,
                        'E5hu': 2
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 1,
                        '2E7hg': 0,
                        '2E7hu': 1,
                        'E1hg': 0,
                        'E1hu': 3,
                        'E3hg': 0,
                        'E3hu': 3,
                        'E5hg': 0,
                        'E5hu': 3
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 2,
                        '2E7hg': 0,
                        '2E7hu': 2,
                        'E1hg': 0,
                        'E1hu': 3,
                        'E3hg': 0,
                        'E3hu': 3,
                        'E5hg': 0,
                        'E5hu': 3
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 2,
                        '2E7hg': 0,
                        '2E7hu': 2,
                        'E1hg': 0,
                        'E1hu': 3,
                        'E3hg': 0,
                        'E3hu': 3,
                        'E5hg': 0,
                        'E5hu': 4
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 2,
                        '2E7hg': 0,
                        '2E7hu': 2,
                        'E1hg': 0,
                        'E1hu': 3,
                        'E3hg': 0,
                        'E3hu': 4,
                        'E5hg': 0,
                        'E5hu': 4
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 2,
                        '2E7hg': 0,
                        '2E7hu': 2,
                        'E1hg': 0,
                        'E1hu': 4,
                        'E3hg': 0,
                        'E3hu': 4,
                        'E5hg': 0,
                        'E5hu': 4
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 2,
                        '2E7hg': 0,
                        '2E7hu': 2,
                        'E1hg': 0,
                        'E1hu': 5,
                        'E3hg': 0,
                        'E3hu': 4,
                        'E5hg': 0,
                        'E5hu': 4
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 2,
                        '2E7hg': 0,
                        '2E7hu': 2,
                        'E1hg': 0,
                        'E1hu': 5,
                        'E3hg': 0,
                        'E3hu': 5,
                        'E5hg': 0,
                        'E5hu': 4
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 2,
                        '2E7hg': 0,
                        '2E7hu': 2,
                        'E1hg': 0,
                        'E1hu': 5,
                        'E3hg': 0,
                        'E3hu': 5,
                        'E5hg': 0,
                        'E5hu': 5
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 3,
                        '2E7hg': 0,
                        '2E7hu': 3,
                        'E1hg': 0,
                        'E1hu': 5,
                        'E3hg': 0,
                        'E3hu': 5,
                        'E5hg': 0,
                        'E5hu': 5
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 3,
                        '2E7hg': 0,
                        '2E7hu': 3,
                        'E1hg': 0,
                        'E1hu': 5,
                        'E3hg': 0,
                        'E3hu': 5,
                        'E5hg': 0,
                        'E5hu': 6
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 3,
                        '2E7hg': 0,
                        '2E7hu': 3,
                        'E1hg': 0,
                        'E1hu': 5,
                        'E3hg': 0,
                        'E3hu': 6,
                        'E5hg': 0,
                        'E5hu': 6
                    },
                    {
                        '1E7hg': 0,
                        '1E7hu': 3,
                        '2E7hg': 0,
                        '2E7hu': 3,
                        'E1hg': 0,
                        'E1hu': 6,
                        'E3hg': 0,
                        'E3hu': 6,
                        'E5hg': 0,
                        'E5hu': 6
                    }
                ]
            }
        },
        'period': 7,
        'twoJ_max_tabulated': 41
    },
    'subgroup_lattice': {
        'counts': {
            'double_classes': 16,
            'double_classes_by_order': {'1': 1, '14': 3, '2': 3, '28': 3, '4': 3, '56': 1, '7': 1, '8': 1},
            'g_classes': 16,
            'g_classes_by_order': {'1': 1, '14': 3, '2': 3, '28': 3, '4': 3, '56': 1, '7': 1, '8': 1},
            'subgroups': 34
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
                'index': 2,
                'lower': 'n00',
                'upper': 'n02',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0],
                    'lower_poles': [{'kind': 'none'}],
                    'lower_symbols': ['E'],
                    'upper_elements': [0, 28]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n00',
                'upper': 'n03',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0],
                    'lower_poles': [{'kind': 'none'}],
                    'lower_symbols': ['E'],
                    'upper_elements': [0, 29]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 7,
                'lower': 'n00',
                'upper': 'n07',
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
                'upper': 'n04',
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
                'upper': 'n05',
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
                'upper': 'n06',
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
                'upper': 'n09',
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
                'upper': 'n05',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 28],
                    'lower_poles': [{'kind': 'none'}, {'kind': 'none'}],
                    'lower_symbols': ['E', 'i'],
                    'upper_elements': [0, 1, 28, 29]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 7,
                'lower': 'n02',
                'upper': 'n10',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 28],
                    'lower_poles': [{'kind': 'none'}, {'kind': 'none'}],
                    'lower_symbols': ['E', 'i'],
                    'upper_elements': [0, 3, 5, 6, 8, 11, 13, 28, 31, 33, 34, 36, 39, 41]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n03',
                'upper': 'n05',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 29],
                    'lower_poles': [{'kind': 'none'}, {'kind': 'none'}],
                    'lower_symbols': ['E', 'bar i'],
                    'upper_elements': [0, 1, 28, 29]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 7,
                'lower': 'n03',
                'upper': 'n11',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 29],
                    'lower_poles': [{'kind': 'none'}, {'kind': 'none'}],
                    'lower_symbols': ['E', 'bar i'],
                    'upper_elements': [0, 3, 5, 6, 8, 11, 13, 29, 30, 32, 35, 37, 38, 40]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n04',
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
                    'upper_elements': [0, 1, 14, 15, 28, 29, 48, 49]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 7,
                'lower': 'n04',
                'upper': 'n12',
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
                'lower': 'n05',
                'upper': 'n08',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 28, 29],
                    'lower_poles': [{'kind': 'none'}, {'kind': 'none'}, {'kind': 'none'}, {'kind': 'none'}],
                    'lower_symbols': ['E', 'bar E', 'i', 'bar i'],
                    'upper_elements': [0, 1, 14, 15, 28, 29, 48, 49]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 7,
                'lower': 'n05',
                'upper': 'n13',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 28, 29],
                    'lower_poles': [{'kind': 'none'}, {'kind': 'none'}, {'kind': 'none'}, {'kind': 'none'}],
                    'lower_symbols': ['E', 'bar E', 'i', 'bar i'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n06',
                'upper': 'n08',
                'witness': {
                    'conjugator': 8,
                    'conjugator_symbol': 'C_7^5',
                    'lower_elements': [0, 1, 48, 49],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'kind': 'none'},
                        {
                            'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        }
                    ],
                    'lower_symbols': ['E', 'bar E', 'sigma_d', 'bar sigma_d'],
                    'upper_elements': [0, 1, 14, 15, 28, 29, 48, 49]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 7,
                'lower': 'n06',
                'upper': 'n14',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 42, 43],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'kind': 'none'},
                        {
                            'cartesian': [
                                (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        }
                    ],
                    'lower_symbols': ['E', 'bar E', 'sigma_d', 'bar sigma_d'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55]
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
                'index': 2,
                'lower': 'n07',
                'upper': 'n10',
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
                    'upper_elements': [0, 3, 5, 6, 8, 11, 13, 28, 31, 33, 34, 36, 39, 41]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n07',
                'upper': 'n11',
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
                    'upper_elements': [0, 3, 5, 6, 8, 11, 13, 29, 30, 32, 35, 37, 38, 40]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 7,
                'lower': 'n08',
                'upper': 'n15',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 14, 15, 28, 29, 48, 49],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'kind': 'none'},
                        {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                        {'kind': 'none'},
                        {'kind': 'none'},
                        {
                            'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        }
                    ],
                    'lower_symbols': ['E', 'bar E', 'C_2', 'bar C_2', 'i', 'bar i', 'sigma_d', 'bar sigma_d'],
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
                'upper': 'n12',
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
                'lower': 'n09',
                'upper': 'n13',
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
                'lower': 'n09',
                'upper': 'n14',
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
                'lower': 'n10',
                'upper': 'n13',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 3, 5, 6, 8, 11, 13, 28, 31, 33, 34, 36, 39, 41],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': [
                        'E',
                        'bar C_7',
                        'bar C_7^6',
                        'C_7^2',
                        'C_7^5',
                        'bar C_7^3',
                        'bar C_7^4',
                        'i',
                        'bar S_14',
                        'bar S_14^13',
                        'S_14^3',
                        'S_14^11',
                        'bar S_14^5',
                        'bar S_14^9'
                    ],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n11',
                'upper': 'n13',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 3, 5, 6, 8, 11, 13, 29, 30, 32, 35, 37, 38, 40],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': [
                        'E',
                        'bar C_7',
                        'bar C_7^6',
                        'C_7^2',
                        'C_7^5',
                        'bar C_7^3',
                        'bar C_7^4',
                        'bar i',
                        'S_14',
                        'S_14^13',
                        'bar S_14^3',
                        'bar S_14^11',
                        'S_14^5',
                        'S_14^9'
                    ],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n12',
                'upper': 'n15',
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
                'lower': 'n13',
                'upper': 'n15',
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
                        'bar C_7^4',
                        'i',
                        'bar i',
                        'S_14',
                        'bar S_14',
                        'S_14^13',
                        'bar S_14^13',
                        'S_14^3',
                        'bar S_14^3',
                        'S_14^11',
                        'bar S_14^11',
                        'S_14^5',
                        'bar S_14^5',
                        'S_14^9',
                        'bar S_14^9'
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
                'lower': 'n14',
                'upper': 'n15',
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
                            'cartesian': [
                                (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                (Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                (Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                Rational(0,1)
                            ],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [
                                (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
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
                        'sigma_d',
                        'bar sigma_d',
                        'sigma_d',
                        'bar sigma_d',
                        'sigma_d',
                        'bar sigma_d',
                        'sigma_d',
                        'bar sigma_d',
                        'sigma_d',
                        'bar sigma_d',
                        'sigma_d',
                        'bar sigma_d',
                        'sigma_d',
                        'bar sigma_d'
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
                    'node': 'n15'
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
                    'node': 'n15'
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
                    'node': 'n15'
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
                    'node': 'n15'
                },
                'normalizer_order': 56,
                'order': 2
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
                    'node': 'n15'
                },
                'class_size': 1,
                'double_class': 'S2',
                'double_symbol': 'C_i',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 28]}],
                    'representative': {
                        'class_ids': ['E', 'i'],
                        'elements': [0, 28],
                        'poles': [{'kind': 'none'}, {'kind': 'none'}],
                        'symbols': ['E', 'i']
                    }
                },
                'id': 'n02',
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
                    'node': 'n15'
                },
                'normalizer_order': 56,
                'order': 2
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
                    'node': 'n15'
                },
                'class_size': 1,
                'double_class': 'S2b',
                'double_symbol': 'C_ib',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 29]}],
                    'representative': {
                        'class_ids': ['E', 'bi'],
                        'elements': [0, 29],
                        'poles': [{'kind': 'none'}, {'kind': 'none'}],
                        'symbols': ['E', 'bar i']
                    }
                },
                'id': 'n03',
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
                    'node': 'n15'
                },
                'normalizer_order': 56,
                'order': 2
            },
            {
                'centralizer': {'elements': [0, 1, 14, 15, 28, 29, 48, 49], 'node': 'n08'},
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
                        'class_ids': ['C2', 'E', 'bC2', 'bE'],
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
                'id': 'n04',
                'index': 14,
                'normal': False,
                'normalizer': {'elements': [0, 1, 14, 15, 28, 29, 48, 49], 'node': 'n08'},
                'normalizer_order': 8,
                'order': 4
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
                    'node': 'n15'
                },
                'class_size': 1,
                'double_class': '2S2',
                'double_symbol': '2C_i',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 1, 28, 29]}],
                    'representative': {
                        'class_ids': ['E', 'bE', 'bi', 'i'],
                        'elements': [0, 1, 28, 29],
                        'poles': [{'kind': 'none'}, {'kind': 'none'}, {'kind': 'none'}, {'kind': 'none'}],
                        'symbols': ['E', 'bar E', 'i', 'bar i']
                    }
                },
                'id': 'n05',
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
                    'node': 'n15'
                },
                'normalizer_order': 56,
                'order': 4
            },
            {
                'centralizer': {'elements': [0, 1, 22, 23, 28, 29, 42, 43], 'node': 'n08'},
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
                        'class_ids': ['E', 'bE', 'bsd', 'sd'],
                        'elements': [0, 1, 42, 43],
                        'poles': [
                            {'kind': 'none'},
                            {'kind': 'none'},
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            }
                        ],
                        'symbols': ['E', 'bar E', 'sigma_d', 'bar sigma_d']
                    }
                },
                'id': 'n06',
                'index': 14,
                'normal': False,
                'normalizer': {'elements': [0, 1, 22, 23, 28, 29, 42, 43], 'node': 'n08'},
                'normalizer_order': 8,
                'order': 4
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41],
                    'node': 'n13'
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
                'id': 'n07',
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
                    'node': 'n15'
                },
                'normalizer_order': 56,
                'order': 7
            },
            {
                'centralizer': {'elements': [0, 1, 14, 15, 28, 29, 48, 49], 'node': 'n08'},
                'class_size': 7,
                'double_class': '2C2h',
                'double_symbol': '2C_2h',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [0, 1, 14, 15, 28, 29, 48, 49]
                        },
                        {
                            'conjugator': 12,
                            'conjugator_symbol': 'C_7^4',
                            'elements': [0, 1, 16, 17, 28, 29, 50, 51]
                        },
                        {
                            'conjugator': 2,
                            'conjugator_symbol': 'C_7',
                            'elements': [0, 1, 18, 19, 28, 29, 52, 53]
                        },
                        {
                            'conjugator': 8,
                            'conjugator_symbol': 'C_7^5',
                            'elements': [0, 1, 20, 21, 28, 29, 54, 55]
                        },
                        {
                            'conjugator': 6,
                            'conjugator_symbol': 'C_7^2',
                            'elements': [0, 1, 22, 23, 28, 29, 42, 43]
                        },
                        {
                            'conjugator': 4,
                            'conjugator_symbol': 'C_7^6',
                            'elements': [0, 1, 24, 25, 28, 29, 44, 45]
                        },
                        {
                            'conjugator': 10,
                            'conjugator_symbol': 'C_7^3',
                            'elements': [0, 1, 26, 27, 28, 29, 46, 47]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C2', 'E', 'bC2', 'bE', 'bi', 'bsd', 'i', 'sd'],
                        'elements': [0, 1, 14, 15, 28, 29, 48, 49],
                        'poles': [
                            {'kind': 'none'},
                            {'kind': 'none'},
                            {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                            {'kind': 'none'},
                            {'kind': 'none'},
                            {
                                'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            }
                        ],
                        'symbols': ['E', 'bar E', 'C_2', 'bar C_2', 'i', 'bar i', 'sigma_d', 'bar sigma_d']
                    }
                },
                'id': 'n08',
                'index': 7,
                'normal': False,
                'normalizer': {'elements': [0, 1, 14, 15, 28, 29, 48, 49], 'node': 'n08'},
                'normalizer_order': 8,
                'order': 8
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41],
                    'node': 'n13'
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
                'id': 'n09',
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
                    'node': 'n15'
                },
                'normalizer_order': 56,
                'order': 14
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41],
                    'node': 'n13'
                },
                'class_size': 1,
                'double_class': 'S14',
                'double_symbol': 'S_14',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [0, 3, 5, 6, 8, 11, 13, 28, 31, 33, 34, 36, 39, 41]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C72', 'E', 'S143', 'bC7', 'bC73', 'bS14', 'bS145', 'i'],
                        'elements': [0, 3, 5, 6, 8, 11, 13, 28, 31, 33, 34, 36, 39, 41],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': [
                            'E',
                            'bar C_7',
                            'bar C_7^6',
                            'C_7^2',
                            'C_7^5',
                            'bar C_7^3',
                            'bar C_7^4',
                            'i',
                            'bar S_14',
                            'bar S_14^13',
                            'S_14^3',
                            'S_14^11',
                            'bar S_14^5',
                            'bar S_14^9'
                        ]
                    }
                },
                'id': 'n10',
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
                    'node': 'n15'
                },
                'normalizer_order': 56,
                'order': 14
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41],
                    'node': 'n13'
                },
                'class_size': 1,
                'double_class': 'S14b',
                'double_symbol': 'S_14b',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [0, 3, 5, 6, 8, 11, 13, 29, 30, 32, 35, 37, 38, 40]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C72', 'E', 'S14', 'S145', 'bC7', 'bC73', 'bS143', 'bi'],
                        'elements': [0, 3, 5, 6, 8, 11, 13, 29, 30, 32, 35, 37, 38, 40],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': [
                            'E',
                            'bar C_7',
                            'bar C_7^6',
                            'C_7^2',
                            'C_7^5',
                            'bar C_7^3',
                            'bar C_7^4',
                            'bar i',
                            'S_14',
                            'S_14^13',
                            'bar S_14^3',
                            'bar S_14^11',
                            'S_14^5',
                            'S_14^9'
                        ]
                    }
                },
                'id': 'n11',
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
                    'node': 'n15'
                },
                'normalizer_order': 56,
                'order': 14
            },
            {
                'centralizer': {'elements': [0, 1, 28, 29], 'node': 'n05'},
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
                        'class_ids': ['C2', 'C7', 'C72', 'C73', 'E', 'bC2', 'bC7', 'bC72', 'bC73', 'bE'],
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
                'id': 'n12',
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
                    'node': 'n15'
                },
                'normalizer_order': 56,
                'order': 28
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41],
                    'node': 'n13'
                },
                'class_size': 1,
                'double_class': '2S14',
                'double_symbol': '2S_14',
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
                        'class_ids': [
                            'C7',
                            'C72',
                            'C73',
                            'E',
                            'S14',
                            'S143',
                            'S145',
                            'bC7',
                            'bC72',
                            'bC73',
                            'bE',
                            'bS14',
                            'bS143',
                            'bS145',
                            'bi',
                            'i'
                        ],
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
                            'bar C_7^4',
                            'i',
                            'bar i',
                            'S_14',
                            'bar S_14',
                            'S_14^13',
                            'bar S_14^13',
                            'S_14^3',
                            'bar S_14^3',
                            'S_14^11',
                            'bar S_14^11',
                            'S_14^5',
                            'bar S_14^5',
                            'S_14^9',
                            'bar S_14^9'
                        ]
                    }
                },
                'id': 'n13',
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
                    'node': 'n15'
                },
                'normalizer_order': 56,
                'order': 28
            },
            {
                'centralizer': {'elements': [0, 1, 28, 29], 'node': 'n05'},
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
                        'class_ids': ['C7', 'C72', 'C73', 'E', 'bC7', 'bC72', 'bC73', 'bE', 'bsd', 'sd'],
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
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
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
                            'sigma_d',
                            'bar sigma_d',
                            'sigma_d',
                            'bar sigma_d',
                            'sigma_d',
                            'bar sigma_d',
                            'sigma_d',
                            'bar sigma_d',
                            'sigma_d',
                            'bar sigma_d',
                            'sigma_d',
                            'bar sigma_d',
                            'sigma_d',
                            'bar sigma_d'
                        ]
                    }
                },
                'id': 'n14',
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
                    'node': 'n15'
                },
                'normalizer_order': 56,
                'order': 28
            },
            {
                'centralizer': {'elements': [0, 1, 28, 29], 'node': 'n05'},
                'class_size': 1,
                'double_class': '2D7d',
                'double_symbol': '2D_7d',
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
                            'S14',
                            'S143',
                            'S145',
                            'bC2',
                            'bC7',
                            'bC72',
                            'bC73',
                            'bE',
                            'bS14',
                            'bS143',
                            'bS145',
                            'bi',
                            'bsd',
                            'i',
                            'sd'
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
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                                    Rational(0,1)
                                ],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                                    (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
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
                            'i',
                            'bar i',
                            'S_14',
                            'bar S_14',
                            'S_14^13',
                            'bar S_14^13',
                            'S_14^3',
                            'bar S_14^3',
                            'S_14^11',
                            'bar S_14^11',
                            'S_14^5',
                            'bar S_14^5',
                            'S_14^9',
                            'bar S_14^9',
                            'sigma_d',
                            'bar sigma_d',
                            'sigma_d',
                            'bar sigma_d',
                            'sigma_d',
                            'bar sigma_d',
                            'sigma_d',
                            'bar sigma_d',
                            'sigma_d',
                            'bar sigma_d',
                            'sigma_d',
                            'bar sigma_d',
                            'sigma_d',
                            'bar sigma_d'
                        ]
                    }
                },
                'id': 'n15',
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
                    'node': 'n15'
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
            'level': 'E1hg',
            'series': {
                'axial': {'denominator': [1, 1, 7], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 1, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 2]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 9, '2,1': 0, '2,2': 11, '3,1': 9},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 5, '2,2': 11, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 9, '2,1': 5, '2,2': 11, '3,1': 9},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E3hg',
            'series': {
                'axial': {'denominator': [1, 2, 7], 'numerator': [1, 0, 0, 1, 1, 0, 0, 1]},
                'polar': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1, 0, 1, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 4, '1,2': 0, '1,3': 10, '2,1': 0, '2,2': 13, '3,1': 10},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 6, '2,2': 13, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 4, '1,2': 6, '1,3': 10, '2,1': 6, '2,2': 13, '3,1': 10},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E5hg',
            'series': {
                'axial': {'denominator': [1, 2, 7], 'numerator': [1, 0, 1, 0, 0, 1, 0, 1]},
                'polar': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 1, 0, 0, 0, 1, 0, 2, 0, 1, 0, 1, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 1, '2,2': 6, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 4, '2,1': 1, '2,2': 6, '3,1': 4},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': '1E7hg',
            'series': {
                'axial': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 14], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 1, '2,2': 6, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 4, '2,1': 1, '2,2': 6, '3,1': 4},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': '2E7hg',
            'series': {
                'axial': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 14], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]}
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
            'level': 'E1hu',
            'series': {
                'axial': {'denominator': [1, 1, 7], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 1, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 2]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 9, '2,1': 0, '2,2': 11, '3,1': 9},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 5, '2,2': 11, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 9, '2,1': 5, '2,2': 11, '3,1': 9},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E3hu',
            'series': {
                'axial': {'denominator': [1, 2, 7], 'numerator': [1, 0, 0, 1, 1, 0, 0, 1]},
                'polar': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1, 0, 1, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 4, '1,2': 0, '1,3': 10, '2,1': 0, '2,2': 13, '3,1': 10},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 6, '2,2': 13, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 4, '1,2': 6, '1,3': 10, '2,1': 6, '2,2': 13, '3,1': 10},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E5hu',
            'series': {
                'axial': {'denominator': [1, 2, 7], 'numerator': [1, 0, 1, 0, 0, 1, 0, 1]},
                'polar': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 1, 0, 0, 0, 1, 0, 2, 0, 1, 0, 1, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 1, '2,2': 6, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 4, '2,1': 1, '2,2': 6, '3,1': 4},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': '1E7hu',
            'series': {
                'axial': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 14], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 1, '2,2': 6, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 4, '2,1': 1, '2,2': 6, '3,1': 4},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': '2E7hu',
            'series': {
                'axial': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 14], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                'axial': {'denominator': [1, 1, 7], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 1, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 2]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 14, '1,2': 0, '1,3': 38, '2,1': 0, '2,2': 47, '3,1': 38},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 25, '2,2': 47, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 14, '1,2': 25, '1,3': 38, '2,1': 25, '2,2': 47, '3,1': 38},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial': {'denominator': [1, 1, 7], 'numerator': [2, 1, 1, 0, 1, 1, 2]},
                'polar': {
                    'denominator': [2, 2, 14],
                    'numerator': [2, 0, 5, 0, 2, 0, 5, 0, 7, 0, 3, 0, 3, 0, 5]
                }
            }
        }
    ]
}
