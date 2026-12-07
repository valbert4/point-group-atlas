# 2C5h (2C_5h): data/json/2C5h.json as a Python dict of SymPy values.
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
                'centralizer_order': 20,
                'display': 'E',
                'element_order': 1,
                'id': 'E',
                'inverse_class': 'E',
                'label': 'E',
                'power_map': 'E',
                'power_maps': {'2': 'E', '5': 'E'},
                'size': 1,
                'su2_turn': [0, 1]
            },
            {
                'ambivalent': True,
                'bar': True,
                'base_class': 'E',
                'centralizer_order': 20,
                'display': '\\bar{E}',
                'element_order': 2,
                'id': 'bE',
                'inverse_class': 'bE',
                'label': 'bar E',
                'power_map': 'E',
                'power_maps': {'2': 'E', '5': 'bE'},
                'size': 1,
                'su2_turn': [1, 1]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'C5',
                'centralizer_order': 20,
                'display': 'C_{5}',
                'element_order': 10,
                'id': 'C5',
                'inverse_class': 'C54',
                'label': 'C_5',
                'power_map': 'C52',
                'power_maps': {'2': 'C52', '5': 'bE'},
                'size': 1,
                'su2_turn': [1, 5]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'C5',
                'centralizer_order': 20,
                'display': '\\bar{C}_{5}',
                'element_order': 5,
                'id': 'bC5',
                'inverse_class': 'bC54',
                'label': 'bar C_5',
                'power_map': 'C52',
                'power_maps': {'2': 'C52', '5': 'E'},
                'size': 1,
                'su2_turn': [6, 5]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'C52',
                'centralizer_order': 20,
                'display': 'C_{5}^{2}',
                'element_order': 5,
                'id': 'C52',
                'inverse_class': 'C53',
                'label': 'C_5^2',
                'power_map': 'bC54',
                'power_maps': {'2': 'bC54', '5': 'E'},
                'size': 1,
                'su2_turn': [2, 5]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'C52',
                'centralizer_order': 20,
                'display': '\\bar{C}_{5}^{2}',
                'element_order': 10,
                'id': 'bC52',
                'inverse_class': 'bC53',
                'label': 'bar C_5^2',
                'power_map': 'bC54',
                'power_maps': {'2': 'bC54', '5': 'bE'},
                'size': 1,
                'su2_turn': [7, 5]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'C53',
                'centralizer_order': 20,
                'display': 'C_{5}^{3}',
                'element_order': 5,
                'id': 'C53',
                'inverse_class': 'C52',
                'label': 'C_5^3',
                'power_map': 'bC5',
                'power_maps': {'2': 'bC5', '5': 'E'},
                'size': 1,
                'su2_turn': [8, 5]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'C53',
                'centralizer_order': 20,
                'display': '\\bar{C}_{5}^{3}',
                'element_order': 10,
                'id': 'bC53',
                'inverse_class': 'bC52',
                'label': 'bar C_5^3',
                'power_map': 'bC5',
                'power_maps': {'2': 'bC5', '5': 'bE'},
                'size': 1,
                'su2_turn': [3, 5]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'C54',
                'centralizer_order': 20,
                'display': 'C_{5}^{4}',
                'element_order': 10,
                'id': 'C54',
                'inverse_class': 'C5',
                'label': 'C_5^4',
                'power_map': 'C53',
                'power_maps': {'2': 'C53', '5': 'bE'},
                'size': 1,
                'su2_turn': [9, 5]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'C54',
                'centralizer_order': 20,
                'display': '\\bar{C}_{5}^{4}',
                'element_order': 5,
                'id': 'bC54',
                'inverse_class': 'bC5',
                'label': 'bar C_5^4',
                'power_map': 'C53',
                'power_maps': {'2': 'C53', '5': 'E'},
                'size': 1,
                'su2_turn': [4, 5]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'sh',
                'centralizer_order': 20,
                'display': '\\sigma_{h}',
                'element_order': 4,
                'id': 'sh',
                'inverse_class': 'bsh',
                'label': 'sigma_h',
                'power_map': 'bE',
                'power_maps': {'2': 'bE', '5': 'sh'},
                'size': 1,
                'su2_turn': [1, 2]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'sh',
                'centralizer_order': 20,
                'display': '\\bar{\\sigma}_{h}',
                'element_order': 4,
                'id': 'bsh',
                'inverse_class': 'sh',
                'label': 'bar sigma_h',
                'power_map': 'bE',
                'power_maps': {'2': 'bE', '5': 'bsh'},
                'size': 1,
                'su2_turn': [3, 2]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'S5',
                'centralizer_order': 20,
                'display': 'S_{5}',
                'element_order': 20,
                'id': 'S5',
                'inverse_class': 'S59',
                'label': 'S_5',
                'power_map': 'bC52',
                'power_maps': {'2': 'bC52', '5': 'sh'},
                'size': 1,
                'su2_turn': [17, 10]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'S5',
                'centralizer_order': 20,
                'display': '\\bar{S}_{5}',
                'element_order': 20,
                'id': 'bS5',
                'inverse_class': 'bS59',
                'label': 'bar S_5',
                'power_map': 'bC52',
                'power_maps': {'2': 'bC52', '5': 'bsh'},
                'size': 1,
                'su2_turn': [7, 10]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'S57',
                'centralizer_order': 20,
                'display': 'S_{5}^{7}',
                'element_order': 20,
                'id': 'S57',
                'inverse_class': 'S53',
                'label': 'S_5^7',
                'power_map': 'C54',
                'power_maps': {'2': 'C54', '5': 'bsh'},
                'size': 1,
                'su2_turn': [19, 10]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'S57',
                'centralizer_order': 20,
                'display': '\\bar{S}_{5}^{7}',
                'element_order': 20,
                'id': 'bS57',
                'inverse_class': 'bS53',
                'label': 'bar S_5^7',
                'power_map': 'C54',
                'power_maps': {'2': 'C54', '5': 'sh'},
                'size': 1,
                'su2_turn': [9, 10]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'S53',
                'centralizer_order': 20,
                'display': 'S_{5}^{3}',
                'element_order': 20,
                'id': 'S53',
                'inverse_class': 'S57',
                'label': 'S_5^3',
                'power_map': 'C5',
                'power_maps': {'2': 'C5', '5': 'sh'},
                'size': 1,
                'su2_turn': [1, 10]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'S53',
                'centralizer_order': 20,
                'display': '\\bar{S}_{5}^{3}',
                'element_order': 20,
                'id': 'bS53',
                'inverse_class': 'bS57',
                'label': 'bar S_5^3',
                'power_map': 'C5',
                'power_maps': {'2': 'C5', '5': 'bsh'},
                'size': 1,
                'su2_turn': [11, 10]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'S59',
                'centralizer_order': 20,
                'display': 'S_{5}^{9}',
                'element_order': 20,
                'id': 'S59',
                'inverse_class': 'S5',
                'label': 'S_5^9',
                'power_map': 'bC53',
                'power_maps': {'2': 'bC53', '5': 'bsh'},
                'size': 1,
                'su2_turn': [3, 10]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'S59',
                'centralizer_order': 20,
                'display': '\\bar{S}_{5}^{9}',
                'element_order': 20,
                'id': 'bS59',
                'inverse_class': 'bS5',
                'label': 'bar S_5^9',
                'power_map': 'bC53',
                'power_maps': {'2': 'bC53', '5': 'sh'},
                'size': 1,
                'su2_turn': [13, 10]
            }
        ],
        'irreps': [
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,20)))
                ],
                'conjugate_of': 'E1hpp',
                'dim': 1,
                'display': "E_{1/2}'",
                'frobenius_schur': 0,
                'id': 'E1hp',
                'image': 'C_20',
                'kernel': 'n00',
                'label': "E_1/2'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,5)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,5)))]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,20)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,20)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,20)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,20)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,20)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,20)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "E_1/2'",
                'pair_label': "E_1/2' E_1/2''",
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,20)))
                ],
                'conjugate_of': 'E3hpp',
                'dim': 1,
                'display': "E_{3/2}'",
                'frobenius_schur': 0,
                'id': 'E3hp',
                'image': 'C_20',
                'kernel': 'n00',
                'label': "E_3/2'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,5)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,5)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,5)))]],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,20)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,20)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,20)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,20)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,20)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,20)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "E_3/2'",
                'pair_label': "E_3/2' E_3/2''",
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
                    Rational(1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                ],
                'conjugate_of': 'E5hpp',
                'dim': 1,
                'display': "E_{5/2}'",
                'frobenius_schur': 0,
                'id': 'E5hp',
                'image': 'C_4',
                'kernel': 'n03',
                'label': "E_5/2'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "E_5/2'",
                'pair_label': "E_5/2' E_5/2''",
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20)))
                ],
                'conjugate_of': 'E7hpp',
                'dim': 1,
                'display': "E_{7/2}'",
                'frobenius_schur': 0,
                'id': 'E7hp',
                'image': 'C_20',
                'kernel': 'n00',
                'label': "E_7/2'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,5)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,5)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,5)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,20)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,20)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,20)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,20)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,20)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,20)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20)))
                            ]
                        ]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "E_7/2'",
                'pair_label': "E_7/2' E_7/2''",
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,20)))
                ],
                'conjugate_of': 'E9hpp',
                'dim': 1,
                'display': "E_{9/2}'",
                'frobenius_schur': 0,
                'id': 'E9hp',
                'image': 'C_20',
                'kernel': 'n00',
                'label': "E_9/2'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,5)))]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,5)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,5)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,20)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,20)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,20)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,20)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,20)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,20)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "E_9/2'",
                'pair_label': "E_9/2' E_9/2''",
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,20)))
                ],
                'conjugate_of': 'E1hp',
                'dim': 1,
                'display': "E_{1/2}''",
                'frobenius_schur': 0,
                'id': 'E1hpp',
                'image': 'C_20',
                'kernel': 'n00',
                'label': "E_1/2''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,5)))]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,5)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,5)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,5)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,20)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,20)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,20)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,20)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,20)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,20)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "E_1/2''",
                'pair_label': "E_1/2' E_1/2''",
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20)))
                ],
                'conjugate_of': 'E3hp',
                'dim': 1,
                'display': "E_{3/2}''",
                'frobenius_schur': 0,
                'id': 'E3hpp',
                'image': 'C_20',
                'kernel': 'n00',
                'label': "E_3/2''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,5)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,5)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,5)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,5)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,20)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,20)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,20)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,20)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,20)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,20)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20)))
                            ]
                        ]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "E_3/2''",
                'pair_label': "E_3/2' E_3/2''",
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
                    Rational(1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                ],
                'conjugate_of': 'E5hp',
                'dim': 1,
                'display': "E_{5/2}''",
                'frobenius_schur': 0,
                'id': 'E5hpp',
                'image': 'C_4',
                'kernel': 'n03',
                'label': "E_5/2''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "E_5/2''",
                'pair_label': "E_5/2' E_5/2''",
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,20)))
                ],
                'conjugate_of': 'E7hp',
                'dim': 1,
                'display': "E_{7/2}''",
                'frobenius_schur': 0,
                'id': 'E7hpp',
                'image': 'C_20',
                'kernel': 'n00',
                'label': "E_7/2''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,5)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,5)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,5)))]],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,20)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,20)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,20)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,20)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,20)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,20)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "E_7/2''",
                'pair_label': "E_7/2' E_7/2''",
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,20)))
                ],
                'conjugate_of': 'E9hp',
                'dim': 1,
                'display': "E_{9/2}''",
                'frobenius_schur': 0,
                'id': 'E9hpp',
                'image': 'C_20',
                'kernel': 'n00',
                'label': "E_9/2''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,5)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,5)))]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,5)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,5)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,20)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,20)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,20)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,20)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,20)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,20)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "E_9/2''",
                'pair_label': "E_9/2' E_9/2''",
                'spinor': True
            }
        ],
        'vector_irreps': 'rotation/C5h#/character_table/irreps'
    },
    'clebsch_gordan': {
        'irreps': [
            'Ap',
            '1E1p',
            '2E1p',
            '1E2p',
            '2E2p',
            'App',
            '1E1pp',
            '2E1pp',
            '1E2pp',
            '2E2pp',
            'E1hp',
            'E3hp',
            'E5hp',
            'E7hp',
            'E9hp',
            'E1hpp',
            'E3hpp',
            'E5hpp',
            'E7hpp',
            'E9hpp'
        ],
        'kind': 'table',
        'products': [
            {
                'a': 'Ap',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'App',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'Ap',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'App',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'Ap',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'App',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'Ap',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'Ap',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'Ap',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'App',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'App',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'App',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hpp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hpp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hpp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            }
        ],
        'vector_products': 'rotation/C5h#/clebsch_gordan/products'
    },
    'elements': {
        'count': 20,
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
                'class_id': 'C5',
                'class_label': 'C_5',
                'euler_sign': 1,
                'index': 2,
                'inverse': 8,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(2,5))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,5)))]
                ],
                'order': 10,
                'parity': 1,
                'su2_turn': [1, 5],
                'symbol': 'C_5'
            },
            {
                'bar': 1,
                'base': 1,
                'class_id': 'bC5',
                'class_label': 'bar C_5',
                'euler_sign': -1,
                'index': 3,
                'inverse': 9,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(2,5))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,5)))]
                ],
                'order': 5,
                'parity': 1,
                'su2_turn': [6, 5],
                'symbol': 'bar C_5'
            },
            {
                'bar': 0,
                'base': 2,
                'class_id': 'C52',
                'class_label': 'C_5^2',
                'euler_sign': 1,
                'index': 4,
                'inverse': 6,
                'matrix': [
                    [
                        (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,5)))]
                ],
                'order': 5,
                'parity': 1,
                'su2_turn': [2, 5],
                'symbol': 'C_5^2'
            },
            {
                'bar': 1,
                'base': 2,
                'class_id': 'bC52',
                'class_label': 'bar C_5^2',
                'euler_sign': -1,
                'index': 5,
                'inverse': 7,
                'matrix': [
                    [
                        (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,5)))]
                ],
                'order': 10,
                'parity': 1,
                'su2_turn': [7, 5],
                'symbol': 'bar C_5^2'
            },
            {
                'bar': 0,
                'base': 3,
                'class_id': 'C53',
                'class_label': 'C_5^3',
                'euler_sign': 1,
                'index': 6,
                'inverse': 4,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(1,5))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5)))
                    ]
                ],
                'order': 5,
                'parity': 1,
                'su2_turn': [8, 5],
                'symbol': 'C_5^3'
            },
            {
                'bar': 1,
                'base': 3,
                'class_id': 'bC53',
                'class_label': 'bar C_5^3',
                'euler_sign': -1,
                'index': 7,
                'inverse': 5,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(1,5))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5)))
                    ]
                ],
                'order': 10,
                'parity': 1,
                'su2_turn': [3, 5],
                'symbol': 'bar C_5^3'
            },
            {
                'bar': 0,
                'base': 4,
                'class_id': 'C54',
                'class_label': 'C_5^4',
                'euler_sign': 1,
                'index': 8,
                'inverse': 2,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(3,5))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(2,5)))]
                ],
                'order': 10,
                'parity': 1,
                'su2_turn': [9, 5],
                'symbol': 'C_5^4'
            },
            {
                'bar': 1,
                'base': 4,
                'class_id': 'bC54',
                'class_label': 'bar C_5^4',
                'euler_sign': -1,
                'index': 9,
                'inverse': 3,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(3,5))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,5)))]
                ],
                'order': 5,
                'parity': 1,
                'su2_turn': [4, 5],
                'symbol': 'bar C_5^4'
            },
            {
                'bar': 0,
                'base': 5,
                'class_id': 'sh',
                'class_label': 'sigma_h',
                'euler_sign': 1,
                'index': 10,
                'inverse': 11,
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
                'base': 5,
                'class_id': 'bsh',
                'class_label': 'bar sigma_h',
                'euler_sign': -1,
                'index': 11,
                'inverse': 10,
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
                'base': 6,
                'class_id': 'S5',
                'class_label': 'S_5',
                'euler_sign': 1,
                'index': 12,
                'inverse': 18,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(3,20))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(7,20)))]
                ],
                'order': 20,
                'parity': -1,
                'su2_turn': [17, 10],
                'symbol': 'S_5'
            },
            {
                'bar': 1,
                'base': 6,
                'class_id': 'bS5',
                'class_label': 'bar S_5',
                'euler_sign': -1,
                'index': 13,
                'inverse': 19,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(3,20))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(7,20)))]
                ],
                'order': 20,
                'parity': -1,
                'su2_turn': [7, 10],
                'symbol': 'bar S_5'
            },
            {
                'bar': 0,
                'base': 7,
                'class_id': 'S57',
                'class_label': 'S_5^7',
                'euler_sign': 1,
                'index': 14,
                'inverse': 16,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(1,20))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20)))
                    ]
                ],
                'order': 20,
                'parity': -1,
                'su2_turn': [19, 10],
                'symbol': 'S_5^7'
            },
            {
                'bar': 1,
                'base': 7,
                'class_id': 'bS57',
                'class_label': 'bar S_5^7',
                'euler_sign': -1,
                'index': 15,
                'inverse': 17,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(1,20))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20)))
                    ]
                ],
                'order': 20,
                'parity': -1,
                'su2_turn': [9, 10],
                'symbol': 'bar S_5^7'
            },
            {
                'bar': 0,
                'base': 8,
                'class_id': 'S53',
                'class_label': 'S_5^3',
                'euler_sign': 1,
                'index': 16,
                'inverse': 14,
                'matrix': [
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,20)))]
                ],
                'order': 20,
                'parity': -1,
                'su2_turn': [1, 10],
                'symbol': 'S_5^3'
            },
            {
                'bar': 1,
                'base': 8,
                'class_id': 'bS53',
                'class_label': 'bar S_5^3',
                'euler_sign': -1,
                'index': 17,
                'inverse': 15,
                'matrix': [
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,20)))]
                ],
                'order': 20,
                'parity': -1,
                'su2_turn': [11, 10],
                'symbol': 'bar S_5^3'
            },
            {
                'bar': 0,
                'base': 9,
                'class_id': 'S59',
                'class_label': 'S_5^9',
                'euler_sign': 1,
                'index': 18,
                'inverse': 12,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(7,20))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,20)))]
                ],
                'order': 20,
                'parity': -1,
                'su2_turn': [3, 10],
                'symbol': 'S_5^9'
            },
            {
                'bar': 1,
                'base': 9,
                'class_id': 'bS59',
                'class_label': 'bar S_5^9',
                'euler_sign': -1,
                'index': 19,
                'inverse': 13,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(7,20))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,20)))]
                ],
                'order': 20,
                'parity': -1,
                'su2_turn': [13, 10],
                'symbol': 'bar S_5^9'
            }
        ],
        'multiplication_table': [
            [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
            [1, 0, 3, 2, 5, 4, 7, 6, 9, 8, 11, 10, 13, 12, 15, 14, 17, 16, 19, 18],
            [2, 3, 4, 5, 7, 6, 8, 9, 0, 1, 13, 12, 14, 15, 16, 17, 18, 19, 10, 11],
            [3, 2, 5, 4, 6, 7, 9, 8, 1, 0, 12, 13, 15, 14, 17, 16, 19, 18, 11, 10],
            [4, 5, 7, 6, 9, 8, 0, 1, 2, 3, 15, 14, 16, 17, 18, 19, 10, 11, 13, 12],
            [5, 4, 6, 7, 8, 9, 1, 0, 3, 2, 14, 15, 17, 16, 19, 18, 11, 10, 12, 13],
            [6, 7, 8, 9, 0, 1, 3, 2, 5, 4, 16, 17, 19, 18, 11, 10, 12, 13, 14, 15],
            [7, 6, 9, 8, 1, 0, 2, 3, 4, 5, 17, 16, 18, 19, 10, 11, 13, 12, 15, 14],
            [8, 9, 0, 1, 2, 3, 5, 4, 6, 7, 18, 19, 11, 10, 12, 13, 14, 15, 16, 17],
            [9, 8, 1, 0, 3, 2, 4, 5, 7, 6, 19, 18, 10, 11, 13, 12, 15, 14, 17, 16],
            [10, 11, 13, 12, 15, 14, 16, 17, 18, 19, 1, 0, 2, 3, 4, 5, 7, 6, 9, 8],
            [11, 10, 12, 13, 14, 15, 17, 16, 19, 18, 0, 1, 3, 2, 5, 4, 6, 7, 8, 9],
            [12, 13, 14, 15, 16, 17, 19, 18, 11, 10, 2, 3, 5, 4, 6, 7, 8, 9, 0, 1],
            [13, 12, 15, 14, 17, 16, 18, 19, 10, 11, 3, 2, 4, 5, 7, 6, 9, 8, 1, 0],
            [14, 15, 16, 17, 18, 19, 11, 10, 12, 13, 4, 5, 6, 7, 8, 9, 0, 1, 2, 3],
            [15, 14, 17, 16, 19, 18, 10, 11, 13, 12, 5, 4, 7, 6, 9, 8, 1, 0, 3, 2],
            [16, 17, 18, 19, 10, 11, 12, 13, 14, 15, 7, 6, 8, 9, 0, 1, 2, 3, 4, 5],
            [17, 16, 19, 18, 11, 10, 13, 12, 15, 14, 6, 7, 9, 8, 1, 0, 3, 2, 5, 4],
            [18, 19, 10, 11, 13, 12, 14, 15, 16, 17, 9, 8, 0, 1, 2, 3, 4, 5, 7, 6],
            [19, 18, 11, 10, 12, 13, 15, 14, 17, 16, 8, 9, 1, 0, 3, 2, 5, 4, 6, 7]
        ]
    },
    'fusion': {
        'identity': 'Ap',
        'irreps': [
            'Ap',
            '1E1p',
            '2E1p',
            '1E2p',
            '2E2p',
            'App',
            '1E1pp',
            '2E1pp',
            '1E2pp',
            '2E2pp',
            'E1hp',
            'E3hp',
            'E5hp',
            'E7hp',
            'E9hp',
            'E1hpp',
            'E3hpp',
            'E5hpp',
            'E7hpp',
            'E9hpp'
        ],
        'kind': 'table',
        'n_irreps': 20,
        'products': [
            {
                'a': 'Ap',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'antisymmetric': [],
                'b': 'E1hp',
                'diagonal': True,
                'display': "1E_1''",
                'symmetric': [{'irrep': '1E1pp', 'mult': 1}],
                'terms': [{'irrep': '1E1pp', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E3hp',
                'diagonal': False,
                'display': "2E_1''",
                'terms': [{'irrep': '2E1pp', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E5hp',
                'diagonal': False,
                'display': "2E_2''",
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E7hp',
                'diagonal': False,
                'display': "1E_2''",
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E9hp',
                'diagonal': False,
                'display': "A''",
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "A'",
                'terms': [{'irrep': 'Ap', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "1E_2'",
                'terms': [{'irrep': '1E2p', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "2E_2'",
                'terms': [{'irrep': '2E2p', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': 'E3hp',
                'antisymmetric': [],
                'b': 'E3hp',
                'diagonal': True,
                'display': "1E_2''",
                'symmetric': [{'irrep': '1E2pp', 'mult': 1}],
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E5hp',
                'diagonal': False,
                'display': "1E_1''",
                'terms': [{'irrep': '1E1pp', 'mult': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E7hp',
                'diagonal': False,
                'display': "A''",
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E9hp',
                'diagonal': False,
                'display': "2E_2''",
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "2E_2'",
                'terms': [{'irrep': '2E2p', 'mult': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "A'",
                'terms': [{'irrep': 'Ap', 'mult': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "1E_2'",
                'terms': [{'irrep': '1E2p', 'mult': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': 'E5hp',
                'antisymmetric': [],
                'b': 'E5hp',
                'diagonal': True,
                'display': "A''",
                'symmetric': [{'irrep': 'App', 'mult': 1}],
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E7hp',
                'diagonal': False,
                'display': "2E_1''",
                'terms': [{'irrep': '2E1pp', 'mult': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E9hp',
                'diagonal': False,
                'display': "1E_2''",
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "1E_2'",
                'terms': [{'irrep': '1E2p', 'mult': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "A'",
                'terms': [{'irrep': 'Ap', 'mult': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "2E_2'",
                'terms': [{'irrep': '2E2p', 'mult': 1}]
            },
            {
                'a': 'E7hp',
                'antisymmetric': [],
                'b': 'E7hp',
                'diagonal': True,
                'display': "2E_2''",
                'symmetric': [{'irrep': '2E2pp', 'mult': 1}],
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E9hp',
                'diagonal': False,
                'display': "1E_1''",
                'terms': [{'irrep': '1E1pp', 'mult': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "2E_2'",
                'terms': [{'irrep': '2E2p', 'mult': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "A'",
                'terms': [{'irrep': 'Ap', 'mult': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "1E_2'",
                'terms': [{'irrep': '1E2p', 'mult': 1}]
            },
            {
                'a': 'E9hp',
                'antisymmetric': [],
                'b': 'E9hp',
                'diagonal': True,
                'display': "2E_1''",
                'symmetric': [{'irrep': '2E1pp', 'mult': 1}],
                'terms': [{'irrep': '2E1pp', 'mult': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "1E_2'",
                'terms': [{'irrep': '1E2p', 'mult': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "2E_2'",
                'terms': [{'irrep': '2E2p', 'mult': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "A'",
                'terms': [{'irrep': 'Ap', 'mult': 1}]
            },
            {
                'a': 'E1hpp',
                'antisymmetric': [],
                'b': 'E1hpp',
                'diagonal': True,
                'display': "2E_1''",
                'symmetric': [{'irrep': '2E1pp', 'mult': 1}],
                'terms': [{'irrep': '2E1pp', 'mult': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "1E_1''",
                'terms': [{'irrep': '1E1pp', 'mult': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "1E_2''",
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "2E_2''",
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "A''",
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': 'E3hpp',
                'antisymmetric': [],
                'b': 'E3hpp',
                'diagonal': True,
                'display': "2E_2''",
                'symmetric': [{'irrep': '2E2pp', 'mult': 1}],
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "2E_1''",
                'terms': [{'irrep': '2E1pp', 'mult': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "A''",
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "1E_2''",
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': 'E5hpp',
                'antisymmetric': [],
                'b': 'E5hpp',
                'diagonal': True,
                'display': "A''",
                'symmetric': [{'irrep': 'App', 'mult': 1}],
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "1E_1''",
                'terms': [{'irrep': '1E1pp', 'mult': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "2E_2''",
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': 'E7hpp',
                'antisymmetric': [],
                'b': 'E7hpp',
                'diagonal': True,
                'display': "1E_2''",
                'symmetric': [{'irrep': '1E2pp', 'mult': 1}],
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "2E_1''",
                'terms': [{'irrep': '2E1pp', 'mult': 1}]
            },
            {
                'a': 'E9hpp',
                'antisymmetric': [],
                'b': 'E9hpp',
                'diagonal': True,
                'display': "1E_1''",
                'symmetric': [{'irrep': '1E1pp', 'mult': 1}],
                'terms': [{'irrep': '1E1pp', 'mult': 1}]
            }
        ],
        'vector_products': 'rotation/C5h#/fusion/products'
    },
    'group': {
        'abstract_type': 'Z_20',
        'alternative_names': [],
        'altmann_T': 63,
        'automorphisms': {
            'class_orbits': [
                ['E'],
                ['bE'],
                ['C5', 'bC52', 'bC53', 'C54'],
                ['bC5', 'C52', 'C53', 'bC54'],
                ['sh', 'bsh'],
                ['S5', 'bS5', 'S57', 'bS57', 'S53', 'bS53', 'S59', 'bS59']
            ],
            'induced_class_orbits': [
                ['E'],
                ['bE'],
                ['C5', 'C54'],
                ['bC5', 'bC54'],
                ['C52', 'C53'],
                ['bC52', 'bC53'],
                ['sh', 'bsh'],
                ['S5', 'S59'],
                ['bS5', 'bS59'],
                ['S57', 'S53'],
                ['bS57', 'bS53']
            ],
            'induced_irrep_orbits': [
                ['Ap'],
                ['1E1p', '2E1p'],
                ['1E2p', '2E2p'],
                ['App'],
                ['1E1pp', '2E1pp'],
                ['1E2pp', '2E2pp'],
                ['E1hp', 'E1hpp'],
                ['E3hp', 'E3hpp'],
                ['E5hp', 'E5hpp'],
                ['E7hp', 'E7hpp'],
                ['E9hp', 'E9hpp']
            ],
            'induced_order': 2,
            'inner_order': 1,
            'irrep_orbits': [
                ['Ap'],
                ['1E1p', '2E1p', '1E2p', '2E2p'],
                ['App'],
                ['1E1pp', '2E1pp', '1E2pp', '2E2pp'],
                ['E1hp', 'E3hp', 'E7hp', 'E9hp', 'E1hpp', 'E3hpp', 'E7hpp', 'E9hpp'],
                ['E5hp', 'E5hpp']
            ],
            'order': 8,
            'outer_order': 8
        },
        'center': {'double_class': '2C5h', 'index': 1, 'node': 'n05', 'order': 20, 'symbol': '2C_5h'},
        'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
        'commutator_subgroup': {'double_class': 'C1', 'index': 20, 'node': 'n00', 'order': 1, 'symbol': 'C_1'},
        'conway_smith': {'reason': 'not-in-source', 'value': None},
        'cover_of': 'rotation/C5h#',
        'gap_smallgroup_id': [20, 2],
        'hermann_mauguin': '^d-10',
        'hk': {'H': '2C_10', 'K': '2C_5'},
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
        'order': 20,
        'product_form': {
            'count': {'direct': 1, 'semidirect': 0},
            'decomposable': True,
            'direct': [
                {
                    'H': {
                        'class_ids': ['C52', 'C53', 'E', 'bC5', 'bC54'],
                        'class_size': 1,
                        'double_class': 'C5',
                        'node': 'n03',
                        'order': 5,
                        'symbol': 'C_5'
                    },
                    'K': {
                        'class_ids': ['E', 'bE', 'bsh', 'sh'],
                        'class_size': 1,
                        'double_class': '2C1v',
                        'node': 'n02',
                        'order': 4,
                        'symbol': '2C_s'
                    },
                    'symbol': 'C_5 x 2C_s'
                }
            ],
            'semidirect': [],
            'su2_subgroup': {
                'double_class': '2C5',
                'improper_complements': [],
                'index': 2,
                'node': 'n04',
                'symbol': '2C_5'
            }
        },
        'schur_multiplier': {'invariants': [], 'order': 1},
        'su2_subgroup': '2C_5',
        'symbol': '2C_5h',
        'symmetry_number': 'rotation/C5h#/group/symmetry_number'
    },
    'harmonics': 'rotation/C5h#/fundamental_domain/harmonics',
    'invariants': {
        'binary': {
            'generators': [
                {'degree': 2, 'poly': {'1': Rational(1,1)}},
                {'degree': 20, 'poly': {'0': Rational(1,1)}},
                {'degree': 20, 'poly': {'20': Rational(1,1)}}
            ],
            'hilbert_series': {
                'denominator': [2, 20],
                'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
            },
            'image_order': 20,
            'relation': {
                'degree': 40,
                'terms': [
                    {'exponents': [0, 1, 1], 'value': Rational(-1,1)},
                    {'exponents': [20, 0, 0], 'value': Rational(1,1)}
                ]
            },
            'semi_invariants': [
                {
                    'generators': [
                        {'degree': 8, 'poly': {'0': Rational(1,1)}},
                        {'degree': 12, 'poly': {'12': Rational(1,1)}}
                    ],
                    'hilbert_series': {'denominator': [2, 20], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1]},
                    'irrep': "1E_1'",
                    'irrep_id': '1E1p'
                },
                {
                    'generators': [
                        {'degree': 8, 'poly': {'8': Rational(1,1)}},
                        {'degree': 12, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {'denominator': [2, 20], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1]},
                    'irrep': "2E_1'",
                    'irrep_id': '2E1p'
                },
                {
                    'generators': [
                        {'degree': 4, 'poly': {'4': Rational(1,1)}},
                        {'degree': 16, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "1E_2'",
                    'irrep_id': '1E2p'
                },
                {
                    'generators': [
                        {'degree': 4, 'poly': {'0': Rational(1,1)}},
                        {'degree': 16, 'poly': {'16': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "2E_2'",
                    'irrep_id': '2E2p'
                },
                {
                    'generators': [
                        {'degree': 10, 'poly': {'0': Rational(1,1)}},
                        {'degree': 10, 'poly': {'10': Rational(1,1)}}
                    ],
                    'hilbert_series': {'denominator': [2, 20], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]},
                    'irrep': "A''",
                    'irrep_id': 'App'
                },
                {
                    'generators': [
                        {'degree': 2, 'poly': {'2': Rational(1,1)}},
                        {'degree': 18, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "1E_1''",
                    'irrep_id': '1E1pp'
                },
                {
                    'generators': [
                        {'degree': 2, 'poly': {'0': Rational(1,1)}},
                        {'degree': 18, 'poly': {'18': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "2E_1''",
                    'irrep_id': '2E1pp'
                },
                {
                    'generators': [
                        {'degree': 6, 'poly': {'0': Rational(1,1)}},
                        {'degree': 14, 'poly': {'14': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "1E_2''",
                    'irrep_id': '1E2pp'
                },
                {
                    'generators': [
                        {'degree': 6, 'poly': {'6': Rational(1,1)}},
                        {'degree': 14, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "2E_2''",
                    'irrep_id': '2E2pp'
                },
                {
                    'generators': [
                        {'degree': 1, 'poly': {'1': Rational(1,1)}},
                        {'degree': 19, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 20],
                        'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp'
                },
                {
                    'generators': [
                        {'degree': 3, 'poly': {'0': Rational(1,1)}},
                        {'degree': 17, 'poly': {'17': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp'
                },
                {
                    'generators': [
                        {'degree': 5, 'poly': {'5': Rational(1,1)}},
                        {'degree': 15, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp'
                },
                {
                    'generators': [
                        {'degree': 7, 'poly': {'0': Rational(1,1)}},
                        {'degree': 13, 'poly': {'13': Rational(1,1)}}
                    ],
                    'hilbert_series': {'denominator': [2, 20], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]},
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp'
                },
                {
                    'generators': [
                        {'degree': 9, 'poly': {'9': Rational(1,1)}},
                        {'degree': 11, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {'denominator': [2, 20], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp'
                },
                {
                    'generators': [
                        {'degree': 1, 'poly': {'0': Rational(1,1)}},
                        {'degree': 19, 'poly': {'19': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 20],
                        'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp'
                },
                {
                    'generators': [
                        {'degree': 3, 'poly': {'3': Rational(1,1)}},
                        {'degree': 17, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp'
                },
                {
                    'generators': [
                        {'degree': 5, 'poly': {'0': Rational(1,1)}},
                        {'degree': 15, 'poly': {'15': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp'
                },
                {
                    'generators': [
                        {'degree': 7, 'poly': {'7': Rational(1,1)}},
                        {'degree': 13, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {'denominator': [2, 20], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]},
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp'
                },
                {
                    'generators': [
                        {'degree': 9, 'poly': {'0': Rational(1,1)}},
                        {'degree': 11, 'poly': {'11': Rational(1,1)}}
                    ],
                    'hilbert_series': {'denominator': [2, 20], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp'
                }
            ],
            'type': 'A_19'
        },
        'molien': {
            'irreps': [
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [20], 'numerator': [1]},
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [20], 'numerator': [1]},
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [4], 'numerator': [1]},
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [20], 'numerator': [1]},
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [20], 'numerator': [1]},
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [20], 'numerator': [1]},
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [20], 'numerator': [1]},
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [4], 'numerator': [1]},
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [20], 'numerator': [1]},
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [20], 'numerator': [1]},
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp'
                }
            ],
            'levels': [
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [2, 20],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'kind': 'complex pair',
                    'members': ['E1hp', 'E1hpp']
                },
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [2, 20],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'kind': 'complex pair',
                    'members': ['E3hp', 'E3hpp']
                },
                {
                    'dim': 2,
                    'hilbert_series': {'denominator': [2, 4], 'numerator': [1, 0, 0, 0, 1]},
                    'kind': 'complex pair',
                    'members': ['E5hp', 'E5hpp']
                },
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [2, 20],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'kind': 'complex pair',
                    'members': ['E7hp', 'E7hpp']
                },
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [2, 20],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'kind': 'complex pair',
                    'members': ['E9hp', 'E9hpp']
                }
            ]
        },
        'vector_pairs': 'rotation/C5h#/invariants/vector_pairs'
    },
    'jj_configurations': {
        'levels': [
            {
                'dim': 2,
                'kind': 'complex pair',
                'members': ['E1hp', 'E1hpp'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                    {
                        'n': 1,
                        'terms': [{'irrep': 'E1hp', 'multiplicity': 1}, {'irrep': 'E1hpp', 'multiplicity': 1}]
                    },
                    {'n': 2, 'terms': [{'irrep': 'Ap', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'complex pair',
                'members': ['E3hp', 'E3hpp'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                    {
                        'n': 1,
                        'terms': [{'irrep': 'E3hp', 'multiplicity': 1}, {'irrep': 'E3hpp', 'multiplicity': 1}]
                    },
                    {'n': 2, 'terms': [{'irrep': 'Ap', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'complex pair',
                'members': ['E5hp', 'E5hpp'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                    {
                        'n': 1,
                        'terms': [{'irrep': 'E5hp', 'multiplicity': 1}, {'irrep': 'E5hpp', 'multiplicity': 1}]
                    },
                    {'n': 2, 'terms': [{'irrep': 'Ap', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'complex pair',
                'members': ['E7hp', 'E7hpp'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                    {
                        'n': 1,
                        'terms': [{'irrep': 'E7hp', 'multiplicity': 1}, {'irrep': 'E7hpp', 'multiplicity': 1}]
                    },
                    {'n': 2, 'terms': [{'irrep': 'Ap', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'complex pair',
                'members': ['E9hp', 'E9hpp'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                    {
                        'n': 1,
                        'terms': [{'irrep': 'E9hp', 'multiplicity': 1}, {'irrep': 'E9hpp', 'multiplicity': 1}]
                    },
                    {'n': 2, 'terms': [{'irrep': 'Ap', 'multiplicity': 1}]}
                ]
            }
        ],
        'rule': 'Lambda^n of the spinor level L, n = 0, ..., dim L: chi = e_n(g), n e_n = sum_{k=1}^{n} (-1)^(k-1) e_(n-k) chi_L(g^k); Lambda^(d-n)(L) = Lambda^n(L) (x) Lambda^d(L)'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2C5h.json.gz',
        'levels': [
            {
                'dimension': 1,
                'level': 'E1hp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 5], 'numerator': [0, 1, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E3hp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 5], 'numerator': [0, 1, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E5hp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 5], 'numerator': [0, 1, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E7hp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 5], 'numerator': [0, 1, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E9hp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 5], 'numerator': [0, 1, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E1hpp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 5], 'numerator': [0, 1, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E3hpp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 5], 'numerator': [0, 1, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E5hpp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 5], 'numerator': [0, 1, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E7hpp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 5], 'numerator': [0, 1, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E9hpp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 5], 'numerator': [0, 1, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [{'irrep': 'Ap', 'multiplicity': 2}, {'irrep': '1E1pp', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': 0,
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 4,
                    'splits_first_order': {'axial': [1], 'polar': [0, 2]}
                },
                'rows': {'axial': {'count': [0, 4, 0, 4, 2]}, 'polar': {'count': [2, 0, 4, 0, 4]}},
                'series': {
                    'axial': {'denominator': [2, 5], 'numerator': [0, 4, 0, 0, 2, 0, 2]},
                    'polar': {'denominator': [2, 5], 'numerator': [2, 0, 2, 0, 0, 4]}
                }
            },
            {
                'dimension': 4,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ap', 'multiplicity': 4},
                        {'irrep': '1E2p', 'multiplicity': 2},
                        {'irrep': '1E1pp', 'multiplicity': 3},
                        {'irrep': '1E2pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 0,
                    'g_matrix_rank': 3,
                    'operator_span': 10,
                    'splits_first_order': {'axial': [1, 2], 'polar': [0, 2]}
                },
                'rows': {'axial': {'count': [0, 10, 2, 16, 12]}, 'polar': {'count': [4, 0, 14, 6, 16]}},
                'series': {
                    'axial': {'denominator': [2, 5], 'numerator': [0, 10, 2, 6, 10, 0, 4]},
                    'polar': {'denominator': [2, 5], 'numerator': [4, 0, 10, 6, 2, 10]}
                }
            }
        ]
    },
    'orbifold': 'rotation/C5h#/orbifold',
    'schema': 'point-group-atlas/double/group/1',
    'spin_orbit_levels': {
        'levels': [
            {
                'orbital': "A'",
                'orbital_id': 'Ap',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "A'",
                'orbital_id': 'Ap',
                'terms': [
                    {'irrep': "A'", 'irrep_id': 'Ap', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "A'",
                'orbital_id': 'Ap',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "A'",
                'orbital_id': 'Ap',
                'terms': [
                    {'irrep': "A'", 'irrep_id': 'Ap', 'multiplicity': 1},
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "A'",
                'orbital_id': 'Ap',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "A'",
                'orbital_id': 'Ap',
                'terms': [
                    {'irrep': "A'", 'irrep_id': 'Ap', 'multiplicity': 1},
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "A'",
                'orbital_id': 'Ap',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "1E_1'",
                'orbital_id': '1E1p',
                'terms': [
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "1E_1'",
                'orbital_id': '1E1p',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "1E_1'",
                'orbital_id': '1E1p',
                'terms': [
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "1E_1'",
                'orbital_id': '1E1p',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "1E_1'",
                'orbital_id': '1E1p',
                'terms': [
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "1E_1'",
                'orbital_id': '1E1p',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "1E_1'",
                'orbital_id': '1E1p',
                'terms': [
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "2E_1'",
                'orbital_id': '2E1p',
                'terms': [
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "2E_1'",
                'orbital_id': '2E1p',
                'terms': [
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "2E_1'",
                'orbital_id': '2E1p',
                'terms': [
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "2E_1'",
                'orbital_id': '2E1p',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "2E_1'",
                'orbital_id': '2E1p',
                'terms': [
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "2E_1'",
                'orbital_id': '2E1p',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "2E_1'",
                'orbital_id': '2E1p',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "1E_2'",
                'orbital_id': '1E2p',
                'terms': [
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "1E_2'",
                'orbital_id': '1E2p',
                'terms': [
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "1E_2'",
                'orbital_id': '1E2p',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "1E_2'",
                'orbital_id': '1E2p',
                'terms': [
                    {'irrep': "A'", 'irrep_id': 'Ap', 'multiplicity': 1},
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "1E_2'",
                'orbital_id': '1E2p',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "1E_2'",
                'orbital_id': '1E2p',
                'terms': [
                    {'irrep': "A'", 'irrep_id': 'Ap', 'multiplicity': 1},
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "1E_2'",
                'orbital_id': '1E2p',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "2E_2'",
                'orbital_id': '2E2p',
                'terms': [
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "2E_2'",
                'orbital_id': '2E2p',
                'terms': [
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "2E_2'",
                'orbital_id': '2E2p',
                'terms': [
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "2E_2'",
                'orbital_id': '2E2p',
                'terms': [
                    {'irrep': "A'", 'irrep_id': 'Ap', 'multiplicity': 1},
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "2E_2'",
                'orbital_id': '2E2p',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "2E_2'",
                'orbital_id': '2E2p',
                'terms': [
                    {'irrep': "A'", 'irrep_id': 'Ap', 'multiplicity': 1},
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "2E_2'",
                'orbital_id': '2E2p',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "A''",
                'orbital_id': 'App',
                'terms': [
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "A''",
                'orbital_id': 'App',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "A''",
                'orbital_id': 'App',
                'terms': [
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "A''",
                'orbital_id': 'App',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "A''",
                'orbital_id': 'App',
                'terms': [
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "A''",
                'orbital_id': 'App',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "A''",
                'orbital_id': 'App',
                'terms': [
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "1E_1''",
                'orbital_id': '1E1pp',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "1E_1''",
                'orbital_id': '1E1pp',
                'terms': [
                    {'irrep': "A'", 'irrep_id': 'Ap', 'multiplicity': 1},
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "1E_1''",
                'orbital_id': '1E1pp',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "1E_1''",
                'orbital_id': '1E1pp',
                'terms': [
                    {'irrep': "A'", 'irrep_id': 'Ap', 'multiplicity': 1},
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "1E_1''",
                'orbital_id': '1E1pp',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "1E_1''",
                'orbital_id': '1E1pp',
                'terms': [
                    {'irrep': "A'", 'irrep_id': 'Ap', 'multiplicity': 1},
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "1E_1''",
                'orbital_id': '1E1pp',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "2E_1''",
                'orbital_id': '2E1pp',
                'terms': [
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "2E_1''",
                'orbital_id': '2E1pp',
                'terms': [
                    {'irrep': "A'", 'irrep_id': 'Ap', 'multiplicity': 1},
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "2E_1''",
                'orbital_id': '2E1pp',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "2E_1''",
                'orbital_id': '2E1pp',
                'terms': [
                    {'irrep': "A'", 'irrep_id': 'Ap', 'multiplicity': 1},
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "2E_1''",
                'orbital_id': '2E1pp',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "2E_1''",
                'orbital_id': '2E1pp',
                'terms': [
                    {'irrep': "A'", 'irrep_id': 'Ap', 'multiplicity': 1},
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "2E_1''",
                'orbital_id': '2E1pp',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "1E_2''",
                'orbital_id': '1E2pp',
                'terms': [
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "1E_2''",
                'orbital_id': '1E2pp',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "1E_2''",
                'orbital_id': '1E2pp',
                'terms': [
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "1E_2''",
                'orbital_id': '1E2pp',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "1E_2''",
                'orbital_id': '1E2pp',
                'terms': [
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "1E_2''",
                'orbital_id': '1E2pp',
                'terms': [
                    {'irrep': "A'", 'irrep_id': 'Ap', 'multiplicity': 1},
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "1E_2''",
                'orbital_id': '1E2pp',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "2E_2''",
                'orbital_id': '2E2pp',
                'terms': [
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "2E_2''",
                'orbital_id': '2E2pp',
                'terms': [
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "2E_2''",
                'orbital_id': '2E2pp',
                'terms': [
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "2E_2''",
                'orbital_id': '2E2pp',
                'terms': [
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "2E_2''",
                'orbital_id': '2E2pp',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "2E_2''",
                'orbital_id': '2E2pp',
                'terms': [
                    {'irrep': "A'", 'irrep_id': 'Ap', 'multiplicity': 1},
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "2E_2''",
                'orbital_id': '2E2pp',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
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
                                'dim': 1,
                                'irrep': "E_1/2'",
                                'irrep_id': 'E1hp',
                                'kappa': 1,
                                'vectors': [{'components': [{'c': Rational(1,1), 'function': 's', 'twoMs': 1}], 'mu': 1}]
                            },
                            {
                                'dim': 1,
                                'irrep': "E_1/2''",
                                'irrep_id': 'E1hpp',
                                'kappa': 1,
                                'vectors': [{'components': [{'c': Rational(1,1), 'function': 's', 'twoMs': -1}], 'mu': 1}]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "A'",
                        'orbital_id': 'Ap'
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
                                'dim': 1,
                                'irrep': "E_7/2'",
                                'irrep_id': 'E7hp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'p_x', 'twoMs': 1},
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': "E_9/2''",
                                'irrep_id': 'E9hpp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'p_x', 'twoMs': -1},
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "1E_1'",
                        'orbital_id': '1E1p'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 1,
                                'irrep': "E_9/2'",
                                'irrep_id': 'E9hp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(-1,1), 'function': 'p_x', 'twoMs': 1},
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': "E_7/2''",
                                'irrep_id': 'E7hpp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'p_x', 'twoMs': -1},
                                            {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "2E_1'",
                        'orbital_id': '2E1p'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 1,
                                'irrep': "E_9/2'",
                                'irrep_id': 'E9hp',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'c': Rational(1,1), 'function': 'p_z', 'twoMs': -1}], 'mu': 1}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': "E_9/2''",
                                'irrep_id': 'E9hpp',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'c': Rational(-1,1), 'function': 'p_z', 'twoMs': 1}], 'mu': 1}
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "A''",
                        'orbital_id': 'App'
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
                                'dim': 1,
                                'irrep': "E_1/2'",
                                'irrep_id': 'E1hp',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'c': Rational(1,1), 'function': 'd_z2', 'twoMs': 1}], 'mu': 1}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': "E_1/2''",
                                'irrep_id': 'E1hpp',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'c': Rational(1,1), 'function': 'd_z2', 'twoMs': -1}], 'mu': 1}
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "A'",
                        'orbital_id': 'Ap'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 1,
                                'irrep': "E_5/2'",
                                'irrep_id': 'E5hp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': 1},
                                            {'c': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': "E_3/2''",
                                'irrep_id': 'E3hpp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': -1},
                                            {'c': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "1E_2'",
                        'orbital_id': '1E2p'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 1,
                                'irrep': "E_3/2'",
                                'irrep_id': 'E3hp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(-1,1), 'function': 'd_x2-y2', 'twoMs': 1},
                                            {'c': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': "E_5/2''",
                                'irrep_id': 'E5hpp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': -1},
                                            {'c': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "2E_2'",
                        'orbital_id': '2E2p'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 1,
                                'irrep': "E_1/2'",
                                'irrep_id': 'E1hp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'd_yz', 'twoMs': -1},
                                            {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': "E_3/2''",
                                'irrep_id': 'E3hpp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'd_yz', 'twoMs': 1},
                                            {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "1E_1''",
                        'orbital_id': '1E1pp'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 1,
                                'irrep': "E_3/2'",
                                'irrep_id': 'E3hp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'd_yz', 'twoMs': -1},
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': "E_1/2''",
                                'irrep_id': 'E1hpp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(-1,1), 'function': 'd_yz', 'twoMs': 1},
                                            {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "2E_1''",
                        'orbital_id': '2E1pp'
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
                                'dim': 1,
                                'irrep': "E_7/2'",
                                'irrep_id': 'E7hp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'f_xz2', 'twoMs': 1},
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': "E_9/2''",
                                'irrep_id': 'E9hpp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'f_xz2', 'twoMs': -1},
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "1E_1'",
                        'orbital_id': '1E1p'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 1,
                                'irrep': "E_9/2'",
                                'irrep_id': 'E9hp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(-1,1), 'function': 'f_xz2', 'twoMs': 1},
                                            {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': "E_7/2''",
                                'irrep_id': 'E7hpp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'f_xz2', 'twoMs': -1},
                                            {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "2E_1'",
                        'orbital_id': '2E1p'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 1,
                                'irrep': "E_5/2'",
                                'irrep_id': 'E5hp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'f_x(x2-3y2)', 'twoMs': 1},
                                            {
                                                'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': "E_3/2''",
                                'irrep_id': 'E3hpp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'f_x(x2-3y2)', 'twoMs': -1},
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
                        'orbital': "1E_2'",
                        'orbital_id': '1E2p'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 1,
                                'irrep': "E_3/2'",
                                'irrep_id': 'E3hp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(-1,1), 'function': 'f_x(x2-3y2)', 'twoMs': 1},
                                            {
                                                'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': "E_5/2''",
                                'irrep_id': 'E5hpp',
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
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "2E_2'",
                        'orbital_id': '2E2p'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 1,
                                'irrep': "E_9/2'",
                                'irrep_id': 'E9hp',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'c': Rational(1,1), 'function': 'f_z3', 'twoMs': -1}], 'mu': 1}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': "E_9/2''",
                                'irrep_id': 'E9hpp',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'c': Rational(-1,1), 'function': 'f_z3', 'twoMs': 1}], 'mu': 1}
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "A''",
                        'orbital_id': 'App'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 1,
                                'irrep': "E_7/2'",
                                'irrep_id': 'E7hp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'f_z(x2-y2)', 'twoMs': -1},
                                            {'c': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': "E_5/2''",
                                'irrep_id': 'E5hpp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'f_z(x2-y2)', 'twoMs': 1},
                                            {'c': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "1E_2''",
                        'orbital_id': '1E2pp'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 1,
                                'irrep': "E_5/2'",
                                'irrep_id': 'E5hp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(1,1), 'function': 'f_z(x2-y2)', 'twoMs': -1},
                                            {'c': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': "E_7/2''",
                                'irrep_id': 'E7hpp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(-1,1), 'function': 'f_z(x2-y2)', 'twoMs': 1},
                                            {'c': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'multiplicity': 1,
                        'orbital': "2E_2''",
                        'orbital_id': '2E2pp'
                    }
                ],
                'shell': 'f'
            }
        ]
    },
    'subduction_basis': {
        'allowed_m': {
            'modulus': 20,
            'residues': [
                {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'residues': [1]},
                {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'residues': [17]},
                {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'residues': [5]},
                {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'residues': [13]},
                {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'residues': [9]},
                {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'residues': [19]},
                {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'residues': [3]},
                {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'residues': [15]},
                {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'residues': [7]},
                {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'residues': [11]}
            ]
        },
        'closed_form': {
            'abelian_index': 1,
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
            'flip': {'reason': 'not-defined-for-family', 'value': None},
            'multiplicity': [
                {
                    'formula': 'floor(2J/20) + floor((2J+1)/20) + 1',
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp'
                },
                {
                    'formula': 'floor((2J+3)/20) + floor((2J+17)/20)',
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp'
                },
                {'formula': 'floor((2J+5)/10)', 'irrep': "E_5/2'", 'irrep_id': 'E5hp'},
                {
                    'formula': 'floor((2J+7)/20) + floor((2J+13)/20)',
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp'
                },
                {
                    'formula': 'floor((2J+9)/20) + floor((2J+11)/20)',
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp'
                },
                {
                    'formula': 'floor(2J/20) + floor((2J+1)/20) + 1',
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp'
                },
                {
                    'formula': 'floor((2J+3)/20) + floor((2J+17)/20)',
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp'
                },
                {'formula': 'floor((2J+5)/10)', 'irrep': "E_5/2''", 'irrep_id': 'E5hpp'},
                {
                    'formula': 'floor((2J+7)/20) + floor((2J+13)/20)',
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp'
                },
                {
                    'formula': 'floor((2J+9)/20) + floor((2J+11)/20)',
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp'
                }
            ],
            'parity_label_map': {
                "E_1/2'": "E_9/2''",
                "E_1/2''": "E_9/2'",
                "E_3/2'": "E_7/2''",
                "E_3/2''": "E_7/2'",
                "E_5/2'": "E_5/2''",
                "E_5/2''": "E_5/2'",
                "E_7/2'": "E_3/2''",
                "E_7/2''": "E_3/2'",
                "E_9/2'": "E_1/2''",
                "E_9/2''": "E_1/2'"
            },
            'parity_rule': 'D^(j,-1)|2G = (D^(j,+1)|2G) (x) det: at parity -1 a block keeps its kets and its label is multiplied by det (parity_label_map); inside a 2-dimensional block the partner order, c and the factor i are set again at that parity',
            'structure_theorem': 'A = 2G n 2C_infh acts diagonally on |j,m>; either 2G = A (abelian) or [2G:A] = 2 with the coset generated by one flip (the field flip: the lift (C_2x, 0) or (sigma_v(xz), 0)) sending |j,m> to a multiple of |j,-m>'
        },
        'enumerated': {
            'block_count': 132,
            'blocks': [
                {
                    'dim': 1,
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 1,
                    'twoJ': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -1,
                    'twoJ': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 1,
                    'twoJ': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -3,
                    'twoJ': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -1,
                    'twoJ': 3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': -1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 3,
                    'twoJ': 3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 1,
                    'twoJ': 5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -3,
                    'twoJ': 5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 5,
                    'twoJ': 5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -1,
                    'twoJ': 5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 3,
                    'twoJ': 5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -5,
                    'twoJ': 5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 1,
                    'twoJ': 7,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -3,
                    'twoJ': 7,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 5,
                    'twoJ': 7,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -7,
                    'twoJ': 7,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -1,
                    'twoJ': 7,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': -1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 3,
                    'twoJ': 7,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -5,
                    'twoJ': 7,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': -5}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 7,
                    'twoJ': 7,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 7}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 1,
                    'twoJ': 9,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -3,
                    'twoJ': 9,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 5,
                    'twoJ': 9,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -7,
                    'twoJ': 9,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 9,
                    'twoJ': 9,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -1,
                    'twoJ': 9,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 3,
                    'twoJ': 9,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -5,
                    'twoJ': 9,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 7,
                    'twoJ': 9,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -9,
                    'twoJ': 9,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 1,
                    'twoJ': 11,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -3,
                    'twoJ': 11,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 5,
                    'twoJ': 11,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -7,
                    'twoJ': 11,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 9,
                    'twoJ': 11,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -11,
                    'twoJ': 11,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -1,
                    'twoJ': 11,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': -1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 3,
                    'twoJ': 11,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -5,
                    'twoJ': 11,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': -5}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 7,
                    'twoJ': 11,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 7}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -9,
                    'twoJ': 11,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': -9}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 11,
                    'twoJ': 11,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 1,
                    'twoJ': 13,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -3,
                    'twoJ': 13,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 5,
                    'twoJ': 13,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -7,
                    'twoJ': 13,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 13,
                    'twoJ': 13,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 9,
                    'twoJ': 13,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -11,
                    'twoJ': 13,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -1,
                    'twoJ': 13,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 3,
                    'twoJ': 13,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -5,
                    'twoJ': 13,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 7,
                    'twoJ': 13,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -13,
                    'twoJ': 13,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -9,
                    'twoJ': 13,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 11,
                    'twoJ': 13,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 1,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -3,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 5,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -15,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -7,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 13,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 9,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -11,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -1,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': -1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 3,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -5,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': -5}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 15,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 15}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 7,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 7}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -13,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': -13}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -9,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': -9}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 11,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 1,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -3,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 17,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 5,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -15,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -7,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 13,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 9,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -11,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -1,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 3,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -17,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -17}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -5,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 15,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 15}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 7,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -13,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -9,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 11,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 1,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -19,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -19}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -3,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 17,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 5,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -15,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -7,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 13,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 9,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -11,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -1,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': -1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 19,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 19}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 3,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -17,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': -17}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -5,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': -5}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 15,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 15}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 7,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 7}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -13,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': -13}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -9,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': -9}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 11,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 1,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -19,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -19}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp',
                    'kappa': 3,
                    'kind': 'single_ket',
                    'seed_twoM': 21,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 21}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -3,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 17,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 5,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -15,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -7,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 13,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 9,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -11,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -1,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 19,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 19}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp',
                    'kappa': 3,
                    'kind': 'single_ket',
                    'seed_twoM': -21,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -21}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 3,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -17,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -17}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -5,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 15,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 15}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 7,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -13,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -9,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 11,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1}]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'generating_function': {
            'denominator': [2, 20],
            'numerators': [
                {
                    'coefficients': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp'
                },
                {
                    'coefficients': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp'
                },
                {
                    'coefficients': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp'
                },
                {
                    'coefficients': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp'
                }
            ]
        },
        'integer_J': 'rotation/C5h#/subduction_basis',
        'status': 'closed-form'
    },
    'subduction_embeddings': {
        'alternative_table_count': 4,
        'count': 6,
        'embeddings': [
            {
                'class_size': 1,
                'elements': [0],
                'id': 'n00',
                'monomorphism': {'count': 1, 'determined': True, 'distinct_subductions': 1, 'map': [0], 'setting': []},
                'normal': True,
                'normalizer_order': 20,
                'preimage_node': 'n01',
                'subgroup': {'double_class': 'C1', 'index': 20, 'order': 1, 'symbol': 'C_1'},
                'transversal': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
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
                'normalizer_order': 20,
                'subduction': [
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
                        'irrep': 'E1hp',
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
                        'irrep': 'E3hp',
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
                        'irrep': 'E5hp',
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
                        'irrep': 'E7hp',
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
                        'irrep': 'E9hp',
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
                        'irrep': 'E1hpp',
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
                        'irrep': 'E3hpp',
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
                        'irrep': 'E5hpp',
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
                        'irrep': 'E7hpp',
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
                        'irrep': 'E9hpp',
                        'terms': [{'irrep': 'A1h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C1', 'index': 10, 'order': 2, 'symbol': '2C_1'},
                'transversal': [0, 2, 4, 6, 8, 10, 12, 14, 16, 18],
                'vector_subduction': 'rotation/C5h#/subduction_embeddings/embeddings/0/subduction'
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 1, 11, 10],
                        'setting': [
                            {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                            {
                                'g_class': 'bsh',
                                'g_index': 11,
                                'g_symbol': 'bar sigma_h',
                                'h_index': 2,
                                'h_symbol': 'sigma_v'
                            }
                        ],
                        'subduction': [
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
                                'irrep': 'E1hp',
                                'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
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
                                'irrep': 'E3hp',
                                'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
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
                                'irrep': 'E5hp',
                                'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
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
                                'irrep': 'E7hp',
                                'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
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
                                'irrep': 'E9hp',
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
                                'irrep': 'E1hpp',
                                'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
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
                                'irrep': 'E3hpp',
                                'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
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
                                'irrep': 'E5hpp',
                                'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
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
                                'irrep': 'E7hpp',
                                'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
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
                                'irrep': 'E9hpp',
                                'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
                            }
                        ],
                        'vector_subduction': 'rotation/C5h#/subduction_embeddings/embeddings/1/subduction'
                    }
                ],
                'class_size': 1,
                'elements': [0, 1, 10, 11],
                'id': 'n02',
                'monomorphism': {
                    'count': 2,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 10, 11],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {
                            'g_class': 'sh',
                            'g_index': 10,
                            'g_symbol': 'sigma_h',
                            'h_index': 2,
                            'h_symbol': 'sigma_v'
                        }
                    ]
                },
                'normal': True,
                'normalizer_order': 20,
                'subduction': [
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
                        'irrep': 'E1hp',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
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
                        'irrep': 'E3hp',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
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
                        'irrep': 'E5hp',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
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
                        'irrep': 'E7hp',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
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
                        'irrep': 'E9hp',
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
                        'irrep': 'E1hpp',
                        'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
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
                        'irrep': 'E3hpp',
                        'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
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
                        'irrep': 'E5hpp',
                        'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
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
                        'irrep': 'E7hpp',
                        'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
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
                        'irrep': 'E9hpp',
                        'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C1v', 'index': 5, 'order': 4, 'symbol': '2C_1v'},
                'transversal': [0, 2, 4, 6, 8],
                'vector_subduction': 'rotation/C5h#/subduction_embeddings/embeddings/1/subduction'
            },
            {
                'class_size': 1,
                'elements': [0, 3, 4, 6, 9],
                'id': 'n03',
                'monomorphism': {
                    'count': 2,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 3, 4, 6, 9],
                    'setting': [
                        {
                            'g_class': 'bC5',
                            'g_index': 3,
                            'g_symbol': 'bar C_5',
                            'h_index': 1,
                            'h_symbol': 'C_5'
                        }
                    ]
                },
                'normal': True,
                'normalizer_order': 20,
                'preimage_node': 'n04',
                'subgroup': {'double_class': 'C5', 'index': 4, 'order': 5, 'symbol': 'C_5'},
                'transversal': [0, 1, 10, 11]
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 1, 8, 9, 6, 7, 4, 5, 2, 3],
                        'setting': [
                            {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                            {'g_class': 'C54', 'g_index': 8, 'g_symbol': 'C_5^4', 'h_index': 2, 'h_symbol': 'C_5'}
                        ],
                        'subduction': [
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
                                'irrep': 'E1hp',
                                'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E3h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E3hp',
                                'terms': [{'irrep': '1E3h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'A5h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E5hp',
                                'terms': [{'irrep': 'A5h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E3h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E7hp',
                                'terms': [{'irrep': '2E3h', 'multiplicity': 1}]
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
                                'irrep': 'E9hp',
                                'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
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
                                'irrep': 'E1hpp',
                                'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E3h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E3hpp',
                                'terms': [{'irrep': '2E3h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'A5h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E5hpp',
                                'terms': [{'irrep': 'A5h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E3h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E7hpp',
                                'terms': [{'irrep': '1E3h', 'multiplicity': 1}]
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
                                'irrep': 'E9hpp',
                                'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
                            }
                        ],
                        'vector_subduction': 'rotation/C5h#/subduction_embeddings/embeddings/2/alternative_settings/0/subduction'
                    }
                ],
                'class_size': 1,
                'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
                'id': 'n04',
                'monomorphism': {
                    'count': 2,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {'g_class': 'C5', 'g_index': 2, 'g_symbol': 'C_5', 'h_index': 2, 'h_symbol': 'C_5'}
                    ]
                },
                'normal': True,
                'normalizer_order': 20,
                'subduction': [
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
                        'irrep': 'E1hp',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E3h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E3hp',
                        'terms': [{'irrep': '2E3h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A5h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E5hp',
                        'terms': [{'irrep': 'A5h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E3h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E7hp',
                        'terms': [{'irrep': '1E3h', 'multiplicity': 1}]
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
                        'irrep': 'E9hp',
                        'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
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
                        'irrep': 'E1hpp',
                        'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E3h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E3hpp',
                        'terms': [{'irrep': '1E3h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A5h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E5hpp',
                        'terms': [{'irrep': 'A5h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E3h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E7hpp',
                        'terms': [{'irrep': '2E3h', 'multiplicity': 1}]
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
                        'irrep': 'E9hpp',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C5', 'index': 2, 'order': 10, 'symbol': '2C_5'},
                'transversal': [0, 10],
                'vector_subduction': 'rotation/C5h#/subduction_embeddings/embeddings/2/subduction'
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 1, 8, 9, 6, 7, 4, 5, 2, 3, 11, 10, 18, 19, 16, 17, 14, 15, 12, 13],
                        'setting': [
                            {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                            {'g_class': 'C54', 'g_index': 8, 'g_symbol': 'C_5^4', 'h_index': 2, 'h_symbol': 'C_5'},
                            {
                                'g_class': 'bsh',
                                'g_index': 11,
                                'g_symbol': 'bar sigma_h',
                                'h_index': 10,
                                'h_symbol': 'sigma_h'
                            }
                        ],
                        'subduction': [
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1hpp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E1hp',
                                'terms': [{'irrep': 'E1hpp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E3hpp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E3hp',
                                'terms': [{'irrep': 'E3hpp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E5hpp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E5hp',
                                'terms': [{'irrep': 'E5hpp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E7hpp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E7hp',
                                'terms': [{'irrep': 'E7hpp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E9hpp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E9hp',
                                'terms': [{'irrep': 'E9hpp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1hp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E1hpp',
                                'terms': [{'irrep': 'E1hp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E3hp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E3hpp',
                                'terms': [{'irrep': 'E3hp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E5hp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E5hpp',
                                'terms': [{'irrep': 'E5hp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E7hp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E7hpp',
                                'terms': [{'irrep': 'E7hp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E9hp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E9hpp',
                                'terms': [{'irrep': 'E9hp', 'multiplicity': 1}]
                            }
                        ],
                        'vector_subduction': 'rotation/C5h#/subduction_embeddings/embeddings/3/alternative_settings/0/subduction'
                    }
                ],
                'class_size': 1,
                'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
                'id': 'n05',
                'monomorphism': {
                    'count': 2,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {'g_class': 'C5', 'g_index': 2, 'g_symbol': 'C_5', 'h_index': 2, 'h_symbol': 'C_5'},
                        {
                            'g_class': 'sh',
                            'g_index': 10,
                            'g_symbol': 'sigma_h',
                            'h_index': 10,
                            'h_symbol': 'sigma_h'
                        }
                    ]
                },
                'normal': True,
                'normalizer_order': 20,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E1hp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E1hp',
                        'terms': [{'irrep': 'E1hp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E3hp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E3hp',
                        'terms': [{'irrep': 'E3hp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E5hp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E5hp',
                        'terms': [{'irrep': 'E5hp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E7hp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E7hp',
                        'terms': [{'irrep': 'E7hp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E9hp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E9hp',
                        'terms': [{'irrep': 'E9hp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E1hpp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E1hpp',
                        'terms': [{'irrep': 'E1hpp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E3hpp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E3hpp',
                        'terms': [{'irrep': 'E3hpp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E5hpp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E5hpp',
                        'terms': [{'irrep': 'E5hpp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E7hpp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E7hpp',
                        'terms': [{'irrep': 'E7hpp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E9hpp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E9hpp',
                        'terms': [{'irrep': 'E9hpp', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C5h', 'index': 1, 'order': 20, 'symbol': '2C_5h'},
                'transversal': [0],
                'vector_subduction': 'rotation/C5h#/subduction_embeddings/embeddings/3/subduction'
            }
        ],
        'embeddings_with_alternative_settings': 4
    },
    'subduction_parent': {
        'domain': 'half-integer J',
        'embedding': {'id': '2C_5h/standard'},
        'integer_J': 'rotation/C5h#/subduction_o3',
        'parities': {
            'g': {
                'increment': {
                    'E1hp': 2,
                    'E1hpp': 2,
                    'E3hp': 2,
                    'E3hpp': 2,
                    'E5hp': 2,
                    'E5hpp': 2,
                    'E7hp': 2,
                    'E7hpp': 2,
                    'E9hp': 2,
                    'E9hpp': 2
                },
                'residues': [
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 0,
                        'E3hpp': 0,
                        'E5hp': 0,
                        'E5hpp': 0,
                        'E7hp': 0,
                        'E7hpp': 0,
                        'E9hp': 0,
                        'E9hpp': 0
                    },
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 0,
                        'E5hpp': 0,
                        'E7hp': 0,
                        'E7hpp': 0,
                        'E9hp': 0,
                        'E9hpp': 0
                    },
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 0,
                        'E7hpp': 0,
                        'E9hp': 0,
                        'E9hpp': 0
                    },
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 0,
                        'E9hpp': 0
                    },
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 2,
                        'E9hpp': 2
                    },
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 2,
                        'E7hpp': 2,
                        'E9hp': 2,
                        'E9hpp': 2
                    },
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 2,
                        'E5hpp': 2,
                        'E7hp': 2,
                        'E7hpp': 2,
                        'E9hp': 2,
                        'E9hpp': 2
                    },
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 2,
                        'E3hpp': 2,
                        'E5hp': 2,
                        'E5hpp': 2,
                        'E7hp': 2,
                        'E7hpp': 2,
                        'E9hp': 2,
                        'E9hpp': 2
                    },
                    {
                        'E1hp': 2,
                        'E1hpp': 2,
                        'E3hp': 2,
                        'E3hpp': 2,
                        'E5hp': 2,
                        'E5hpp': 2,
                        'E7hp': 2,
                        'E7hpp': 2,
                        'E9hp': 2,
                        'E9hpp': 2
                    }
                ],
                'table': [
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 0,
                        'E3hpp': 0,
                        'E5hp': 0,
                        'E5hpp': 0,
                        'E7hp': 0,
                        'E7hpp': 0,
                        'E9hp': 0,
                        'E9hpp': 0
                    },
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 0,
                        'E5hpp': 0,
                        'E7hp': 0,
                        'E7hpp': 0,
                        'E9hp': 0,
                        'E9hpp': 0
                    },
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 0,
                        'E7hpp': 0,
                        'E9hp': 0,
                        'E9hpp': 0
                    },
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 0,
                        'E9hpp': 0
                    },
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 2,
                        'E9hpp': 2
                    },
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 2,
                        'E7hpp': 2,
                        'E9hp': 2,
                        'E9hpp': 2
                    },
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 2,
                        'E5hpp': 2,
                        'E7hp': 2,
                        'E7hpp': 2,
                        'E9hp': 2,
                        'E9hpp': 2
                    },
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 2,
                        'E3hpp': 2,
                        'E5hp': 2,
                        'E5hpp': 2,
                        'E7hp': 2,
                        'E7hpp': 2,
                        'E9hp': 2,
                        'E9hpp': 2
                    },
                    {
                        'E1hp': 2,
                        'E1hpp': 2,
                        'E3hp': 2,
                        'E3hpp': 2,
                        'E5hp': 2,
                        'E5hpp': 2,
                        'E7hp': 2,
                        'E7hpp': 2,
                        'E9hp': 2,
                        'E9hpp': 2
                    },
                    {
                        'E1hp': 3,
                        'E1hpp': 3,
                        'E3hp': 2,
                        'E3hpp': 2,
                        'E5hp': 2,
                        'E5hpp': 2,
                        'E7hp': 2,
                        'E7hpp': 2,
                        'E9hp': 2,
                        'E9hpp': 2
                    },
                    {
                        'E1hp': 3,
                        'E1hpp': 3,
                        'E3hp': 3,
                        'E3hpp': 3,
                        'E5hp': 2,
                        'E5hpp': 2,
                        'E7hp': 2,
                        'E7hpp': 2,
                        'E9hp': 2,
                        'E9hpp': 2
                    },
                    {
                        'E1hp': 3,
                        'E1hpp': 3,
                        'E3hp': 3,
                        'E3hpp': 3,
                        'E5hp': 3,
                        'E5hpp': 3,
                        'E7hp': 2,
                        'E7hpp': 2,
                        'E9hp': 2,
                        'E9hpp': 2
                    },
                    {
                        'E1hp': 3,
                        'E1hpp': 3,
                        'E3hp': 3,
                        'E3hpp': 3,
                        'E5hp': 3,
                        'E5hpp': 3,
                        'E7hp': 3,
                        'E7hpp': 3,
                        'E9hp': 2,
                        'E9hpp': 2
                    },
                    {
                        'E1hp': 3,
                        'E1hpp': 3,
                        'E3hp': 3,
                        'E3hpp': 3,
                        'E5hp': 3,
                        'E5hpp': 3,
                        'E7hp': 3,
                        'E7hpp': 3,
                        'E9hp': 3,
                        'E9hpp': 3
                    },
                    {
                        'E1hp': 3,
                        'E1hpp': 3,
                        'E3hp': 3,
                        'E3hpp': 3,
                        'E5hp': 3,
                        'E5hpp': 3,
                        'E7hp': 3,
                        'E7hpp': 3,
                        'E9hp': 4,
                        'E9hpp': 4
                    },
                    {
                        'E1hp': 3,
                        'E1hpp': 3,
                        'E3hp': 3,
                        'E3hpp': 3,
                        'E5hp': 3,
                        'E5hpp': 3,
                        'E7hp': 4,
                        'E7hpp': 4,
                        'E9hp': 4,
                        'E9hpp': 4
                    },
                    {
                        'E1hp': 3,
                        'E1hpp': 3,
                        'E3hp': 3,
                        'E3hpp': 3,
                        'E5hp': 4,
                        'E5hpp': 4,
                        'E7hp': 4,
                        'E7hpp': 4,
                        'E9hp': 4,
                        'E9hpp': 4
                    },
                    {
                        'E1hp': 3,
                        'E1hpp': 3,
                        'E3hp': 4,
                        'E3hpp': 4,
                        'E5hp': 4,
                        'E5hpp': 4,
                        'E7hp': 4,
                        'E7hpp': 4,
                        'E9hp': 4,
                        'E9hpp': 4
                    },
                    {
                        'E1hp': 4,
                        'E1hpp': 4,
                        'E3hp': 4,
                        'E3hpp': 4,
                        'E5hp': 4,
                        'E5hpp': 4,
                        'E7hp': 4,
                        'E7hpp': 4,
                        'E9hp': 4,
                        'E9hpp': 4
                    },
                    {
                        'E1hp': 5,
                        'E1hpp': 5,
                        'E3hp': 4,
                        'E3hpp': 4,
                        'E5hp': 4,
                        'E5hpp': 4,
                        'E7hp': 4,
                        'E7hpp': 4,
                        'E9hp': 4,
                        'E9hpp': 4
                    }
                ]
            },
            'u': {
                'increment': {
                    'E1hp': 2,
                    'E1hpp': 2,
                    'E3hp': 2,
                    'E3hpp': 2,
                    'E5hp': 2,
                    'E5hpp': 2,
                    'E7hp': 2,
                    'E7hpp': 2,
                    'E9hp': 2,
                    'E9hpp': 2
                },
                'residues': [
                    {
                        'E1hp': 0,
                        'E1hpp': 0,
                        'E3hp': 0,
                        'E3hpp': 0,
                        'E5hp': 0,
                        'E5hpp': 0,
                        'E7hp': 0,
                        'E7hpp': 0,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 0,
                        'E1hpp': 0,
                        'E3hp': 0,
                        'E3hpp': 0,
                        'E5hp': 0,
                        'E5hpp': 0,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 0,
                        'E1hpp': 0,
                        'E3hp': 0,
                        'E3hpp': 0,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 0,
                        'E1hpp': 0,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 2,
                        'E1hpp': 2,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 2,
                        'E1hpp': 2,
                        'E3hp': 2,
                        'E3hpp': 2,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 2,
                        'E1hpp': 2,
                        'E3hp': 2,
                        'E3hpp': 2,
                        'E5hp': 2,
                        'E5hpp': 2,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 2,
                        'E1hpp': 2,
                        'E3hp': 2,
                        'E3hpp': 2,
                        'E5hp': 2,
                        'E5hpp': 2,
                        'E7hp': 2,
                        'E7hpp': 2,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 2,
                        'E1hpp': 2,
                        'E3hp': 2,
                        'E3hpp': 2,
                        'E5hp': 2,
                        'E5hpp': 2,
                        'E7hp': 2,
                        'E7hpp': 2,
                        'E9hp': 2,
                        'E9hpp': 2
                    }
                ],
                'table': [
                    {
                        'E1hp': 0,
                        'E1hpp': 0,
                        'E3hp': 0,
                        'E3hpp': 0,
                        'E5hp': 0,
                        'E5hpp': 0,
                        'E7hp': 0,
                        'E7hpp': 0,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 0,
                        'E1hpp': 0,
                        'E3hp': 0,
                        'E3hpp': 0,
                        'E5hp': 0,
                        'E5hpp': 0,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 0,
                        'E1hpp': 0,
                        'E3hp': 0,
                        'E3hpp': 0,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 0,
                        'E1hpp': 0,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 1,
                        'E1hpp': 1,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 2,
                        'E1hpp': 2,
                        'E3hp': 1,
                        'E3hpp': 1,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 2,
                        'E1hpp': 2,
                        'E3hp': 2,
                        'E3hpp': 2,
                        'E5hp': 1,
                        'E5hpp': 1,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 2,
                        'E1hpp': 2,
                        'E3hp': 2,
                        'E3hpp': 2,
                        'E5hp': 2,
                        'E5hpp': 2,
                        'E7hp': 1,
                        'E7hpp': 1,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 2,
                        'E1hpp': 2,
                        'E3hp': 2,
                        'E3hpp': 2,
                        'E5hp': 2,
                        'E5hpp': 2,
                        'E7hp': 2,
                        'E7hpp': 2,
                        'E9hp': 1,
                        'E9hpp': 1
                    },
                    {
                        'E1hp': 2,
                        'E1hpp': 2,
                        'E3hp': 2,
                        'E3hpp': 2,
                        'E5hp': 2,
                        'E5hpp': 2,
                        'E7hp': 2,
                        'E7hpp': 2,
                        'E9hp': 2,
                        'E9hpp': 2
                    },
                    {
                        'E1hp': 2,
                        'E1hpp': 2,
                        'E3hp': 2,
                        'E3hpp': 2,
                        'E5hp': 2,
                        'E5hpp': 2,
                        'E7hp': 2,
                        'E7hpp': 2,
                        'E9hp': 3,
                        'E9hpp': 3
                    },
                    {
                        'E1hp': 2,
                        'E1hpp': 2,
                        'E3hp': 2,
                        'E3hpp': 2,
                        'E5hp': 2,
                        'E5hpp': 2,
                        'E7hp': 3,
                        'E7hpp': 3,
                        'E9hp': 3,
                        'E9hpp': 3
                    },
                    {
                        'E1hp': 2,
                        'E1hpp': 2,
                        'E3hp': 2,
                        'E3hpp': 2,
                        'E5hp': 3,
                        'E5hpp': 3,
                        'E7hp': 3,
                        'E7hpp': 3,
                        'E9hp': 3,
                        'E9hpp': 3
                    },
                    {
                        'E1hp': 2,
                        'E1hpp': 2,
                        'E3hp': 3,
                        'E3hpp': 3,
                        'E5hp': 3,
                        'E5hpp': 3,
                        'E7hp': 3,
                        'E7hpp': 3,
                        'E9hp': 3,
                        'E9hpp': 3
                    },
                    {
                        'E1hp': 3,
                        'E1hpp': 3,
                        'E3hp': 3,
                        'E3hpp': 3,
                        'E5hp': 3,
                        'E5hpp': 3,
                        'E7hp': 3,
                        'E7hpp': 3,
                        'E9hp': 3,
                        'E9hpp': 3
                    },
                    {
                        'E1hp': 4,
                        'E1hpp': 4,
                        'E3hp': 3,
                        'E3hpp': 3,
                        'E5hp': 3,
                        'E5hpp': 3,
                        'E7hp': 3,
                        'E7hpp': 3,
                        'E9hp': 3,
                        'E9hpp': 3
                    },
                    {
                        'E1hp': 4,
                        'E1hpp': 4,
                        'E3hp': 4,
                        'E3hpp': 4,
                        'E5hp': 3,
                        'E5hpp': 3,
                        'E7hp': 3,
                        'E7hpp': 3,
                        'E9hp': 3,
                        'E9hpp': 3
                    },
                    {
                        'E1hp': 4,
                        'E1hpp': 4,
                        'E3hp': 4,
                        'E3hpp': 4,
                        'E5hp': 4,
                        'E5hpp': 4,
                        'E7hp': 3,
                        'E7hpp': 3,
                        'E9hp': 3,
                        'E9hpp': 3
                    },
                    {
                        'E1hp': 4,
                        'E1hpp': 4,
                        'E3hp': 4,
                        'E3hpp': 4,
                        'E5hp': 4,
                        'E5hpp': 4,
                        'E7hp': 4,
                        'E7hpp': 4,
                        'E9hp': 3,
                        'E9hpp': 3
                    },
                    {
                        'E1hp': 4,
                        'E1hpp': 4,
                        'E3hp': 4,
                        'E3hpp': 4,
                        'E5hp': 4,
                        'E5hpp': 4,
                        'E7hp': 4,
                        'E7hpp': 4,
                        'E9hp': 4,
                        'E9hpp': 4
                    },
                    {
                        'E1hp': 4,
                        'E1hpp': 4,
                        'E3hp': 4,
                        'E3hpp': 4,
                        'E5hp': 4,
                        'E5hpp': 4,
                        'E7hp': 4,
                        'E7hpp': 4,
                        'E9hp': 5,
                        'E9hpp': 5
                    }
                ]
            }
        },
        'period': 10,
        'twoJ_max_tabulated': 41
    },
    'subgroup_lattice': {
        'counts': {
            'double_classes': 6,
            'double_classes_by_order': {'1': 1, '10': 1, '2': 1, '20': 1, '4': 1, '5': 1},
            'g_classes': 6,
            'g_classes_by_order': {'1': 1, '10': 1, '2': 1, '20': 1, '4': 1, '5': 1},
            'subgroups': 6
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
                'index': 5,
                'lower': 'n00',
                'upper': 'n03',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0],
                    'lower_poles': [{'kind': 'none'}],
                    'lower_symbols': ['E'],
                    'upper_elements': [0, 3, 4, 6, 9]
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
                    'upper_elements': [0, 1, 10, 11]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 5,
                'lower': 'n01',
                'upper': 'n04',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1],
                    'lower_poles': [{'kind': 'none'}, {'kind': 'none'}],
                    'lower_symbols': ['E', 'bar E'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 5,
                'lower': 'n02',
                'upper': 'n05',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 10, 11],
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
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n03',
                'upper': 'n04',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 3, 4, 6, 9],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'bar C_5', 'C_5^2', 'C_5^3', 'bar C_5^4'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n04',
                'upper': 'n05',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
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
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': [
                        'E',
                        'bar E',
                        'C_5',
                        'bar C_5',
                        'C_5^2',
                        'bar C_5^2',
                        'C_5^3',
                        'bar C_5^3',
                        'C_5^4',
                        'bar C_5^4'
                    ],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
                }
            }
        ],
        'nodes': [
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
                    'node': 'n05'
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
                'index': 20,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
                    'node': 'n05'
                },
                'normalizer_order': 20,
                'order': 1
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
                    'node': 'n05'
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
                'index': 10,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
                    'node': 'n05'
                },
                'normalizer_order': 20,
                'order': 2
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
                    'node': 'n05'
                },
                'class_size': 1,
                'double_class': '2C1v',
                'double_symbol': '2C_s',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 1, 10, 11]}],
                    'representative': {
                        'class_ids': ['E', 'bE', 'bsh', 'sh'],
                        'elements': [0, 1, 10, 11],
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
                'id': 'n02',
                'index': 5,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
                    'node': 'n05'
                },
                'normalizer_order': 20,
                'order': 4
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
                    'node': 'n05'
                },
                'class_size': 1,
                'double_class': 'C5',
                'double_symbol': 'C_5',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 3, 4, 6, 9]}],
                    'representative': {
                        'class_ids': ['C52', 'C53', 'E', 'bC5', 'bC54'],
                        'elements': [0, 3, 4, 6, 9],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'bar C_5', 'C_5^2', 'C_5^3', 'bar C_5^4']
                    }
                },
                'id': 'n03',
                'index': 4,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
                    'node': 'n05'
                },
                'normalizer_order': 20,
                'order': 5
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
                    'node': 'n05'
                },
                'class_size': 1,
                'double_class': '2C5',
                'double_symbol': '2C_5',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C5', 'C52', 'C53', 'C54', 'E', 'bC5', 'bC52', 'bC53', 'bC54', 'bE'],
                        'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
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
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': [
                            'E',
                            'bar E',
                            'C_5',
                            'bar C_5',
                            'C_5^2',
                            'bar C_5^2',
                            'C_5^3',
                            'bar C_5^3',
                            'C_5^4',
                            'bar C_5^4'
                        ]
                    }
                },
                'id': 'n04',
                'index': 2,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
                    'node': 'n05'
                },
                'normalizer_order': 20,
                'order': 10
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
                    'node': 'n05'
                },
                'class_size': 1,
                'double_class': '2C5h',
                'double_symbol': '2C_5h',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
                        }
                    ],
                    'representative': {
                        'class_ids': [
                            'C5',
                            'C52',
                            'C53',
                            'C54',
                            'E',
                            'S5',
                            'S53',
                            'S57',
                            'S59',
                            'bC5',
                            'bC52',
                            'bC53',
                            'bC54',
                            'bE',
                            'bS5',
                            'bS53',
                            'bS57',
                            'bS59',
                            'bsh',
                            'sh'
                        ],
                        'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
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
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': [
                            'E',
                            'bar E',
                            'C_5',
                            'bar C_5',
                            'C_5^2',
                            'bar C_5^2',
                            'C_5^3',
                            'bar C_5^3',
                            'C_5^4',
                            'bar C_5^4',
                            'sigma_h',
                            'bar sigma_h',
                            'S_5',
                            'bar S_5',
                            'S_5^7',
                            'bar S_5^7',
                            'S_5^3',
                            'bar S_5^3',
                            'S_5^9',
                            'bar S_5^9'
                        ]
                    }
                },
                'id': 'n05',
                'index': 1,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
                    'node': 'n05'
                },
                'normalizer_order': 20,
                'order': 20
            }
        ]
    },
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E1hp',
            'series': {
                'axial': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E3hp',
            'series': {
                'axial': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E5hp',
            'series': {
                'axial': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E7hp',
            'series': {
                'axial': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E9hp',
            'series': {
                'axial': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E1hpp',
            'series': {
                'axial': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E3hpp',
            'series': {
                'axial': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E5hpp',
            'series': {
                'axial': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E7hpp',
            'series': {
                'axial': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E9hpp',
            'series': {
                'axial': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 10, '1,2': 0, '1,3': 22, '2,1': 0, '2,2': 28, '3,1': 22},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 2, '2,1': 16, '2,2': 28, '3,1': 2},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 10, '1,2': 16, '1,3': 22, '2,1': 16, '2,2': 28, '3,1': 22},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial': {'denominator': [1, 1, 10], 'numerator': [2, 0, 0, 0, 0, 0, 0, 0, 0, 2]},
                'polar': {'denominator': [2, 2, 5], 'numerator': [2, 0, 2, 0, 0, 4]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 28, '1,2': 8, '1,3': 74, '2,1': 8, '2,2': 92, '3,1': 74},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 2, '1,2': 8, '1,3': 22, '2,1': 50, '2,2': 92, '3,1': 22},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 28, '1,2': 50, '1,3': 74, '2,1': 50, '2,2': 92, '3,1': 74},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial': {'denominator': [1, 1, 10], 'numerator': [4, 2, 2, 0, 0, 0, 0, 2, 2, 4]},
                'polar': {'denominator': [2, 2, 5], 'numerator': [4, 0, 10, 6, 2, 10]}
            }
        }
    ]
}
