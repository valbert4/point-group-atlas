# 2C9h (2C_9h): data/json/2C9h.json as a Python dict of SymPy values.
# Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors).
from sympy import I, Rational, S, exp, pi

o3d = {
    'character_table': {
        'class_count': 36,
        'classes': [
            {
                'ambivalent': True,
                'bar': False,
                'base_class': 'E',
                'centralizer_order': 36,
                'display': 'E',
                'element_order': 1,
                'id': 'E',
                'inverse_class': 'E',
                'label': 'E',
                'power_map': 'E',
                'power_maps': {'2': 'E', '3': 'E'},
                'size': 1,
                'su2_turn': [0, 1]
            },
            {
                'ambivalent': True,
                'bar': True,
                'base_class': 'E',
                'centralizer_order': 36,
                'display': '\\bar{E}',
                'element_order': 2,
                'id': 'bE',
                'inverse_class': 'bE',
                'label': 'bar E',
                'power_map': 'E',
                'power_maps': {'2': 'E', '3': 'bE'},
                'size': 1,
                'su2_turn': [1, 1]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'C9',
                'centralizer_order': 36,
                'display': 'C_{9}',
                'element_order': 18,
                'id': 'C9',
                'inverse_class': 'C98',
                'label': 'C_9',
                'power_map': 'C92',
                'power_maps': {'2': 'C92', '3': 'C3'},
                'size': 1,
                'su2_turn': [1, 9]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'C9',
                'centralizer_order': 36,
                'display': '\\bar{C}_{9}',
                'element_order': 9,
                'id': 'bC9',
                'inverse_class': 'bC98',
                'label': 'bar C_9',
                'power_map': 'C92',
                'power_maps': {'2': 'C92', '3': 'bC3'},
                'size': 1,
                'su2_turn': [10, 9]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'C92',
                'centralizer_order': 36,
                'display': 'C_{9}^{2}',
                'element_order': 9,
                'id': 'C92',
                'inverse_class': 'C97',
                'label': 'C_9^2',
                'power_map': 'C94',
                'power_maps': {'2': 'C94', '3': 'bC32'},
                'size': 1,
                'su2_turn': [2, 9]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'C92',
                'centralizer_order': 36,
                'display': '\\bar{C}_{9}^{2}',
                'element_order': 18,
                'id': 'bC92',
                'inverse_class': 'bC97',
                'label': 'bar C_9^2',
                'power_map': 'C94',
                'power_maps': {'2': 'C94', '3': 'C32'},
                'size': 1,
                'su2_turn': [11, 9]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'C3',
                'centralizer_order': 36,
                'display': 'C_{3}',
                'element_order': 6,
                'id': 'C3',
                'inverse_class': 'C32',
                'label': 'C_3',
                'power_map': 'bC32',
                'power_maps': {'2': 'bC32', '3': 'bE'},
                'size': 1,
                'su2_turn': [1, 3]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'C3',
                'centralizer_order': 36,
                'display': '\\bar{C}_{3}',
                'element_order': 3,
                'id': 'bC3',
                'inverse_class': 'bC32',
                'label': 'bar C_3',
                'power_map': 'bC32',
                'power_maps': {'2': 'bC32', '3': 'E'},
                'size': 1,
                'su2_turn': [4, 3]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'C94',
                'centralizer_order': 36,
                'display': 'C_{9}^{4}',
                'element_order': 9,
                'id': 'C94',
                'inverse_class': 'C95',
                'label': 'C_9^4',
                'power_map': 'bC98',
                'power_maps': {'2': 'bC98', '3': 'bC3'},
                'size': 1,
                'su2_turn': [4, 9]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'C94',
                'centralizer_order': 36,
                'display': '\\bar{C}_{9}^{4}',
                'element_order': 18,
                'id': 'bC94',
                'inverse_class': 'bC95',
                'label': 'bar C_9^4',
                'power_map': 'bC98',
                'power_maps': {'2': 'bC98', '3': 'C3'},
                'size': 1,
                'su2_turn': [13, 9]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'C95',
                'centralizer_order': 36,
                'display': 'C_{9}^{5}',
                'element_order': 9,
                'id': 'C95',
                'inverse_class': 'C94',
                'label': 'C_9^5',
                'power_map': 'bC9',
                'power_maps': {'2': 'bC9', '3': 'bC32'},
                'size': 1,
                'su2_turn': [14, 9]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'C95',
                'centralizer_order': 36,
                'display': '\\bar{C}_{9}^{5}',
                'element_order': 18,
                'id': 'bC95',
                'inverse_class': 'bC94',
                'label': 'bar C_9^5',
                'power_map': 'bC9',
                'power_maps': {'2': 'bC9', '3': 'C32'},
                'size': 1,
                'su2_turn': [5, 9]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'C32',
                'centralizer_order': 36,
                'display': 'C_{3}^{2}',
                'element_order': 6,
                'id': 'C32',
                'inverse_class': 'C3',
                'label': 'C_3^2',
                'power_map': 'bC3',
                'power_maps': {'2': 'bC3', '3': 'bE'},
                'size': 1,
                'su2_turn': [5, 3]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'C32',
                'centralizer_order': 36,
                'display': '\\bar{C}_{3}^{2}',
                'element_order': 3,
                'id': 'bC32',
                'inverse_class': 'bC3',
                'label': 'bar C_3^2',
                'power_map': 'bC3',
                'power_maps': {'2': 'bC3', '3': 'E'},
                'size': 1,
                'su2_turn': [2, 3]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'C97',
                'centralizer_order': 36,
                'display': 'C_{9}^{7}',
                'element_order': 9,
                'id': 'C97',
                'inverse_class': 'C92',
                'label': 'C_9^7',
                'power_map': 'C95',
                'power_maps': {'2': 'C95', '3': 'bC3'},
                'size': 1,
                'su2_turn': [16, 9]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'C97',
                'centralizer_order': 36,
                'display': '\\bar{C}_{9}^{7}',
                'element_order': 18,
                'id': 'bC97',
                'inverse_class': 'bC92',
                'label': 'bar C_9^7',
                'power_map': 'C95',
                'power_maps': {'2': 'C95', '3': 'C3'},
                'size': 1,
                'su2_turn': [7, 9]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'C98',
                'centralizer_order': 36,
                'display': 'C_{9}^{8}',
                'element_order': 18,
                'id': 'C98',
                'inverse_class': 'C9',
                'label': 'C_9^8',
                'power_map': 'C97',
                'power_maps': {'2': 'C97', '3': 'C32'},
                'size': 1,
                'su2_turn': [17, 9]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'C98',
                'centralizer_order': 36,
                'display': '\\bar{C}_{9}^{8}',
                'element_order': 9,
                'id': 'bC98',
                'inverse_class': 'bC9',
                'label': 'bar C_9^8',
                'power_map': 'C97',
                'power_maps': {'2': 'C97', '3': 'bC32'},
                'size': 1,
                'su2_turn': [8, 9]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'sh',
                'centralizer_order': 36,
                'display': '\\sigma_{h}',
                'element_order': 4,
                'id': 'sh',
                'inverse_class': 'bsh',
                'label': 'sigma_h',
                'power_map': 'bE',
                'power_maps': {'2': 'bE', '3': 'bsh'},
                'size': 1,
                'su2_turn': [1, 2]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'sh',
                'centralizer_order': 36,
                'display': '\\bar{\\sigma}_{h}',
                'element_order': 4,
                'id': 'bsh',
                'inverse_class': 'sh',
                'label': 'bar sigma_h',
                'power_map': 'bE',
                'power_maps': {'2': 'bE', '3': 'sh'},
                'size': 1,
                'su2_turn': [3, 2]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'S9',
                'centralizer_order': 36,
                'display': 'S_{9}',
                'element_order': 36,
                'id': 'S9',
                'inverse_class': 'S917',
                'label': 'S_9',
                'power_map': 'bC92',
                'power_maps': {'2': 'bC92', '3': 'bS3'},
                'size': 1,
                'su2_turn': [29, 18]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'S9',
                'centralizer_order': 36,
                'display': '\\bar{S}_{9}',
                'element_order': 36,
                'id': 'bS9',
                'inverse_class': 'bS917',
                'label': 'bar S_9',
                'power_map': 'bC92',
                'power_maps': {'2': 'bC92', '3': 'S3'},
                'size': 1,
                'su2_turn': [11, 18]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'S911',
                'centralizer_order': 36,
                'display': 'S_{9}^{11}',
                'element_order': 36,
                'id': 'S911',
                'inverse_class': 'S97',
                'label': 'S_9^11',
                'power_map': 'bC94',
                'power_maps': {'2': 'bC94', '3': 'bS35'},
                'size': 1,
                'su2_turn': [31, 18]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'S911',
                'centralizer_order': 36,
                'display': '\\bar{S}_{9}^{11}',
                'element_order': 36,
                'id': 'bS911',
                'inverse_class': 'bS97',
                'label': 'bar S_9^11',
                'power_map': 'bC94',
                'power_maps': {'2': 'bC94', '3': 'S35'},
                'size': 1,
                'su2_turn': [13, 18]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'S3',
                'centralizer_order': 36,
                'display': 'S_{3}',
                'element_order': 12,
                'id': 'S3',
                'inverse_class': 'S35',
                'label': 'S_3',
                'power_map': 'C32',
                'power_maps': {'2': 'C32', '3': 'bsh'},
                'size': 1,
                'su2_turn': [11, 6]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'S3',
                'centralizer_order': 36,
                'display': '\\bar{S}_{3}',
                'element_order': 12,
                'id': 'bS3',
                'inverse_class': 'bS35',
                'label': 'bar S_3',
                'power_map': 'C32',
                'power_maps': {'2': 'C32', '3': 'sh'},
                'size': 1,
                'su2_turn': [5, 6]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'S913',
                'centralizer_order': 36,
                'display': 'S_{9}^{13}',
                'element_order': 36,
                'id': 'S913',
                'inverse_class': 'S95',
                'label': 'S_9^13',
                'power_map': 'C98',
                'power_maps': {'2': 'C98', '3': 'S3'},
                'size': 1,
                'su2_turn': [35, 18]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'S913',
                'centralizer_order': 36,
                'display': '\\bar{S}_{9}^{13}',
                'element_order': 36,
                'id': 'bS913',
                'inverse_class': 'bS95',
                'label': 'bar S_9^13',
                'power_map': 'C98',
                'power_maps': {'2': 'C98', '3': 'bS3'},
                'size': 1,
                'su2_turn': [17, 18]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'S95',
                'centralizer_order': 36,
                'display': 'S_{9}^{5}',
                'element_order': 36,
                'id': 'S95',
                'inverse_class': 'S913',
                'label': 'S_9^5',
                'power_map': 'C9',
                'power_maps': {'2': 'C9', '3': 'S35'},
                'size': 1,
                'su2_turn': [1, 18]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'S95',
                'centralizer_order': 36,
                'display': '\\bar{S}_{9}^{5}',
                'element_order': 36,
                'id': 'bS95',
                'inverse_class': 'bS913',
                'label': 'bar S_9^5',
                'power_map': 'C9',
                'power_maps': {'2': 'C9', '3': 'bS35'},
                'size': 1,
                'su2_turn': [19, 18]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'S35',
                'centralizer_order': 36,
                'display': 'S_{3}^{5}',
                'element_order': 12,
                'id': 'S35',
                'inverse_class': 'S3',
                'label': 'S_3^5',
                'power_map': 'C3',
                'power_maps': {'2': 'C3', '3': 'sh'},
                'size': 1,
                'su2_turn': [1, 6]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'S35',
                'centralizer_order': 36,
                'display': '\\bar{S}_{3}^{5}',
                'element_order': 12,
                'id': 'bS35',
                'inverse_class': 'bS3',
                'label': 'bar S_3^5',
                'power_map': 'C3',
                'power_maps': {'2': 'C3', '3': 'bsh'},
                'size': 1,
                'su2_turn': [7, 6]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'S97',
                'centralizer_order': 36,
                'display': 'S_{9}^{7}',
                'element_order': 36,
                'id': 'S97',
                'inverse_class': 'S911',
                'label': 'S_9^7',
                'power_map': 'bC95',
                'power_maps': {'2': 'bC95', '3': 'bS3'},
                'size': 1,
                'su2_turn': [5, 18]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'S97',
                'centralizer_order': 36,
                'display': '\\bar{S}_{9}^{7}',
                'element_order': 36,
                'id': 'bS97',
                'inverse_class': 'bS911',
                'label': 'bar S_9^7',
                'power_map': 'bC95',
                'power_maps': {'2': 'bC95', '3': 'S3'},
                'size': 1,
                'su2_turn': [23, 18]
            },
            {
                'ambivalent': False,
                'bar': False,
                'base_class': 'S917',
                'centralizer_order': 36,
                'display': 'S_{9}^{17}',
                'element_order': 36,
                'id': 'S917',
                'inverse_class': 'S9',
                'label': 'S_9^17',
                'power_map': 'bC97',
                'power_maps': {'2': 'bC97', '3': 'bS35'},
                'size': 1,
                'su2_turn': [7, 18]
            },
            {
                'ambivalent': False,
                'bar': True,
                'base_class': 'S917',
                'centralizer_order': 36,
                'display': '\\bar{S}_{9}^{17}',
                'element_order': 36,
                'id': 'bS917',
                'inverse_class': 'bS9',
                'label': 'bar S_9^17',
                'power_map': 'bC97',
                'power_maps': {'2': 'bC97', '3': 'S35'},
                'size': 1,
                'su2_turn': [25, 18]
            }
        ],
        'irreps': [
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,36)))
                ],
                'conjugate_of': 'E1hpp',
                'dim': 1,
                'display': "E_{1/2}'",
                'frobenius_schur': 0,
                'id': 'E1hp',
                'image': 'C_36',
                'kernel': 'n00',
                'label': "E_1/2'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,36)))]]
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
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    Rational(-1,1),
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    Rational(-1,1),
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                ],
                'conjugate_of': 'E3hpp',
                'dim': 1,
                'display': "E_{3/2}'",
                'frobenius_schur': 0,
                'id': 'E3hp',
                'image': 'C_12',
                'kernel': 'n02',
                'label': "E_3/2'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ]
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
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36)))
                ],
                'conjugate_of': 'E5hpp',
                'dim': 1,
                'display': "E_{5/2}'",
                'frobenius_schur': 0,
                'id': 'E5hp',
                'image': 'C_36',
                'kernel': 'n00',
                'label': "E_5/2'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ]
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
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36)))
                ],
                'conjugate_of': 'E7hpp',
                'dim': 1,
                'display': "E_{7/2}'",
                'frobenius_schur': 0,
                'id': 'E7hp',
                'image': 'C_36',
                'kernel': 'n00',
                'label': "E_7/2'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,36)))]]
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
                    Rational(-1,1),
                    Rational(1,1),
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
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                ],
                'conjugate_of': 'E9hpp',
                'dim': 1,
                'display': "E_{9/2}'",
                'frobenius_schur': 0,
                'id': 'E9hp',
                'image': 'C_4',
                'kernel': 'n05',
                'label': "E_9/2'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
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
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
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
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36)))
                ],
                'conjugate_of': 'E11hpp',
                'dim': 1,
                'display': "E_{11/2}'",
                'frobenius_schur': 0,
                'id': 'E11hp',
                'image': 'C_36',
                'kernel': 'n00',
                'label': "E_11/2'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "E_11/2'",
                'pair_label': "E_11/2' E_11/2''",
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36)))
                ],
                'conjugate_of': 'E13hpp',
                'dim': 1,
                'display': "E_{13/2}'",
                'frobenius_schur': 0,
                'id': 'E13hp',
                'image': 'C_36',
                'kernel': 'n00',
                'label': "E_13/2'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,36)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "E_13/2'",
                'pair_label': "E_13/2' E_13/2''",
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    Rational(-1,1),
                    Rational(1,1),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    Rational(-1,1),
                    Rational(1,1),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)))
                ],
                'conjugate_of': 'E15hpp',
                'dim': 1,
                'display': "E_{15/2}'",
                'frobenius_schur': 0,
                'id': 'E15hp',
                'image': 'C_12',
                'kernel': 'n02',
                'label': "E_15/2'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "E_15/2'",
                'pair_label': "E_15/2' E_15/2''",
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(11,36)))
                ],
                'conjugate_of': 'E17hpp',
                'dim': 1,
                'display': "E_{17/2}'",
                'frobenius_schur': 0,
                'id': 'E17hp',
                'image': 'C_36',
                'kernel': 'n00',
                'label': "E_17/2'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(11,36)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "E_17/2'",
                'pair_label': "E_17/2' E_17/2''",
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(11,36)))
                ],
                'conjugate_of': 'E1hp',
                'dim': 1,
                'display': "E_{1/2}''",
                'frobenius_schur': 0,
                'id': 'E1hpp',
                'image': 'C_36',
                'kernel': 'n00',
                'label': "E_1/2''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(11,36)))]]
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
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    Rational(-1,1),
                    Rational(1,1),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    Rational(-1,1),
                    Rational(1,1),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)))
                ],
                'conjugate_of': 'E3hp',
                'dim': 1,
                'display': "E_{3/2}''",
                'frobenius_schur': 0,
                'id': 'E3hpp',
                'image': 'C_12',
                'kernel': 'n02',
                'label': "E_3/2''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]]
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
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36)))
                ],
                'conjugate_of': 'E5hp',
                'dim': 1,
                'display': "E_{5/2}''",
                'frobenius_schur': 0,
                'id': 'E5hpp',
                'image': 'C_36',
                'kernel': 'n00',
                'label': "E_5/2''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,36)))]]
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
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36)))
                ],
                'conjugate_of': 'E7hp',
                'dim': 1,
                'display': "E_{7/2}''",
                'frobenius_schur': 0,
                'id': 'E7hpp',
                'image': 'C_36',
                'kernel': 'n00',
                'label': "E_7/2''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ]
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
                    Rational(-1,1),
                    Rational(1,1),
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
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                ],
                'conjugate_of': 'E9hp',
                'dim': 1,
                'display': "E_{9/2}''",
                'frobenius_schur': 0,
                'id': 'E9hpp',
                'image': 'C_4',
                'kernel': 'n05',
                'label': "E_9/2''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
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
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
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
                'mulliken': "E_9/2''",
                'pair_label': "E_9/2' E_9/2''",
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36)))
                ],
                'conjugate_of': 'E11hp',
                'dim': 1,
                'display': "E_{11/2}''",
                'frobenius_schur': 0,
                'id': 'E11hpp',
                'image': 'C_36',
                'kernel': 'n00',
                'label': "E_11/2''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,36)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "E_11/2''",
                'pair_label': "E_11/2' E_11/2''",
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36)))
                ],
                'conjugate_of': 'E13hp',
                'dim': 1,
                'display': "E_{13/2}''",
                'frobenius_schur': 0,
                'id': 'E13hpp',
                'image': 'C_36',
                'kernel': 'n00',
                'label': "E_13/2''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "E_13/2''",
                'pair_label': "E_13/2' E_13/2''",
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    Rational(-1,1),
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    Rational(-1,1),
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                ],
                'conjugate_of': 'E15hp',
                'dim': 1,
                'display': "E_{15/2}''",
                'frobenius_schur': 0,
                'id': 'E15hpp',
                'image': 'C_12',
                'kernel': 'n02',
                'label': "E_15/2''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[Rational(-1,1)]],
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "E_15/2''",
                'pair_label': "E_15/2' E_15/2''",
                'spinor': True
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                    (Rational(1,1)*exp(2*pi*I*Rational(7,36)))
                ],
                'conjugate_of': 'E17hp',
                'dim': 1,
                'display': "E_{17/2}''",
                'frobenius_schur': 0,
                'id': 'E17hpp',
                'image': 'C_36',
                'kernel': 'n00',
                'label': "E_17/2''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,9)))]],
                        [[(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,9)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,3)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,9)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(11,36)))]],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [
                            [
                                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,12)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,36)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(7,36)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(7,36)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "E_17/2''",
                'pair_label': "E_17/2' E_17/2''",
                'spinor': True
            }
        ],
        'vector_irreps': 'rotation/C9h#/character_table/irreps'
    },
    'clebsch_gordan': {
        'irreps': [
            'Ap',
            '1E1p',
            '2E1p',
            '1E2p',
            '2E2p',
            '1E3p',
            '2E3p',
            '1E4p',
            '2E4p',
            'App',
            '1E1pp',
            '2E1pp',
            '1E2pp',
            '2E2pp',
            '1E3pp',
            '2E3pp',
            '1E4pp',
            '2E4pp',
            'E1hp',
            'E3hp',
            'E5hp',
            'E7hp',
            'E9hp',
            'E11hp',
            'E13hp',
            'E15hp',
            'E17hp',
            'E1hpp',
            'E3hpp',
            'E5hpp',
            'E7hpp',
            'E9hpp',
            'E11hpp',
            'E13hpp',
            'E15hpp',
            'E17hpp'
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
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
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
                'a': 'Ap',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hpp',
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
                        'c': 'E15hp',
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
                        'c': 'E17hp',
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
                        'c': 'E11hp',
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
                        'c': 'E13hp',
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
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E11hp',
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
                'b': 'E13hp',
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
                'b': 'E15hp',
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
                'b': 'E17hp',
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
                        'c': 'E17hpp',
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
                        'c': 'E13hpp',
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
                        'c': 'E15hpp',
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
                        'c': 'E9hpp',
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
                        'c': 'E11hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E11hpp',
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
                'b': 'E13hpp',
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
                'b': 'E15hpp',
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
                'b': 'E17hpp',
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
                        'c': 'E17hp',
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
                        'c': 'E13hp',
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
                        'c': 'E15hp',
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
                        'c': 'E9hp',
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
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E11hp',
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
                'b': 'E13hp',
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
                'b': 'E15hp',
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
                'b': 'E17hp',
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
                        'c': 'E15hpp',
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
                        'c': 'E17hpp',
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
                        'c': 'E11hpp',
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
                        'c': 'E13hpp',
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
                        'c': 'E7hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E11hpp',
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
                'b': 'E13hpp',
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
                'b': 'E15hpp',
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
                'b': 'E17hpp',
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
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E11hp',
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
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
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
                        'c': 'E11hpp',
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
                'a': '1E2p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E13hpp',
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
                'b': 'E15hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hpp',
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
                        'c': 'E11hp',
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
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E13hp',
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
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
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
                        'c': 'E13hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E11hpp',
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
                'a': '2E2p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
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
                'a': '1E3p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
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
                'a': '1E3p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E13hp',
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
                'a': '1E3p',
                'b': 'E15hp',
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
                'a': '1E3p',
                'b': 'E17hp',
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
                'a': '1E3p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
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
                'a': '1E3p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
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
                'a': '1E3p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E11hpp',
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
                'a': '1E3p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E15hpp',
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
                'a': '1E3p',
                'b': 'E17hpp',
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
                'a': '2E3p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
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
                'a': '2E3p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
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
                'a': '2E3p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E11hp',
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
                'a': '2E3p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E15hp',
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
                'a': '2E3p',
                'b': 'E17hp',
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
                'a': '2E3p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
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
                'a': '2E3p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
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
                'a': '2E3p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E13hpp',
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
                'a': '2E3p',
                'b': 'E15hpp',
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
                'a': '2E3p',
                'b': 'E17hpp',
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
                'a': '1E4p',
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
                'a': '1E4p',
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
                'a': '1E4p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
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
                'a': '1E4p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E11hp',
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
                'a': '1E4p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E15hp',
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
                'a': '1E4p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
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
                'a': '1E4p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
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
                'a': '1E4p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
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
                'a': '1E4p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E13hpp',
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
                'a': '1E4p',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E17hpp',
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
                'a': '2E4p',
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
                'a': '2E4p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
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
                'a': '2E4p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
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
                'a': '2E4p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E13hp',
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
                'a': '2E4p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E17hp',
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
                'a': '2E4p',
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
                'a': '2E4p',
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
                'a': '2E4p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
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
                'a': '2E4p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E11hpp',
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
                'a': '2E4p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E15hpp',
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
                'a': '2E4p',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hpp',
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
                        'c': 'E17hpp',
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
                        'c': 'E15hpp',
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
                        'c': 'E13hpp',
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
                        'c': 'E11hpp',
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
                        'c': 'E9hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E11hp',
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
                'b': 'E13hp',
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
                'b': 'E15hp',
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
                'b': 'E17hp',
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
                        'c': 'E17hp',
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
                        'c': 'E15hp',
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
                        'c': 'E13hp',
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
                        'c': 'E11hp',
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
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E11hpp',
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
                'b': 'E13hpp',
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
                'b': 'E15hpp',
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
                'b': 'E17hpp',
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
                        'c': 'E11hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E11hp',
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
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hpp',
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
                'a': '1E1pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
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
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hpp',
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
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E11hpp',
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
                'a': '2E1pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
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
                        'c': 'E13hpp',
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
                        'c': 'E17hpp',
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
                        'c': 'E9hpp',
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
                        'c': 'E15hpp',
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
                        'c': 'E5hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E13hp',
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
                'b': 'E15hp',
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
                'b': 'E17hp',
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
                        'c': 'E15hp',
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
                        'c': 'E11hp',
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
                        'c': 'E17hp',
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
                        'c': 'E7hp',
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
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E11hpp',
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
                'b': 'E13hpp',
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
                'b': 'E15hpp',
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
                'b': 'E17hpp',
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
                        'c': 'E15hpp',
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
                        'c': 'E11hpp',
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
                        'c': 'E17hpp',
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
                        'c': 'E7hpp',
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
                        'c': 'E13hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E11hp',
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
                'b': 'E13hp',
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
                'b': 'E15hp',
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
                'b': 'E17hp',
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
                        'c': 'E13hp',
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
                        'c': 'E17hp',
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
                        'c': 'E9hp',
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
                        'c': 'E15hp',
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
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E13hpp',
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
                'b': 'E15hpp',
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
                'b': 'E17hpp',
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
                'a': '1E3pp',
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
                'a': '1E3pp',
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
                'a': '1E3pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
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
                'a': '1E3pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E11hp',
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
                'a': '1E3pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E15hp',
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
                'a': '1E3pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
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
                'a': '1E3pp',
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
                'a': '1E3pp',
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
                'a': '1E3pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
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
                'a': '1E3pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E13hpp',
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
                'a': '1E3pp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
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
                'a': '2E3pp',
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
                'a': '2E3pp',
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
                'a': '2E3pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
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
                'a': '2E3pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E13hp',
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
                'a': '2E3pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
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
                'a': '2E3pp',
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
                'a': '2E3pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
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
                'a': '2E3pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E11hpp',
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
                'a': '2E3pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E15hpp',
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
                'a': '2E3pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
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
                'a': '1E4pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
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
                'a': '1E4pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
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
                'a': '1E4pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E13hp',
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
                'a': '1E4pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E17hp',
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
                'a': '1E4pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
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
                'a': '1E4pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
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
                'a': '1E4pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E11hpp',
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
                'a': '1E4pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E15hpp',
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
                'a': '1E4pp',
                'b': 'E17hpp',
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
                'a': '2E4pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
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
                'a': '2E4pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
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
                'a': '2E4pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E11hp',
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
                'a': '2E4pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hpp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E15hp',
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
                'a': '2E4pp',
                'b': 'E17hp',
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
                'a': '2E4pp',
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
                'a': '2E4pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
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
                'a': '2E4pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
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
                'a': '2E4pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E13hpp',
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
                'a': '2E4pp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E17hpp',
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
                        'c': '1E3pp',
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
                        'c': '2E3pp',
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
                        'c': '2E4pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E13hp',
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
                'b': 'E15hp',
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
                'b': 'E17hp',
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
                        'c': '1E4p',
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
                        'c': '2E4p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E15hpp',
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
                'b': 'E17hpp',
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
                        'c': '2E3pp',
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
                        'c': '1E4pp',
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
                        'c': '1E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E11hp',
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
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E4pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E15hp',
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
                'b': 'E17hp',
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
                        'c': '2E4p',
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
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E13hpp',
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
                'b': 'E15hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E17hpp',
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
                        'c': '2E4pp',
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
                        'c': '2E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E13hp',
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
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E17hp',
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
                        'c': '1E4p',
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
                        'c': '2E3p',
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
                'a': 'E5hp',
                'b': 'E11hpp',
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
                'b': 'E13hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E4p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E15hpp',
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
                'b': 'E17hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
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
                        'c': '1E2pp',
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
                'b': 'E11hp',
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
                'a': 'E7hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E15hp',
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
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E4pp',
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
                        'c': '2E4p',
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
                        'c': '1E3p',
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
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E11hpp',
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
                'a': 'E7hp',
                'b': 'E13hpp',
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
                'b': 'E15hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3p',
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
                        'c': 'App',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E11hp',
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
                'b': 'E13hp',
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
                'a': 'E9hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4pp',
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
                        'c': '1E4p',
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
                        'c': '2E3p',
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
                        'c': '2E1p',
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
                'a': 'E9hp',
                'b': 'E11hpp',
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
                'b': 'E13hpp',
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
                'b': 'E15hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E4p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E11hp',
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
                'a': 'E11hp',
                'b': 'E13hp',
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
                'a': 'E11hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E4pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E4p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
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
                'a': 'E11hp',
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
                'a': 'E11hp',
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
                'a': 'E11hp',
                'b': 'E11hpp',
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
                'a': 'E11hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E15hpp',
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
                'a': 'E11hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E15hp',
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
                'a': 'E13hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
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
                'a': 'E13hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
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
                'a': 'E13hp',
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
                'a': 'E13hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E13hpp',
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
                'a': 'E13hp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E4p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E17hpp',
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
                'a': 'E15hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E17hp',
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
                'a': 'E15hp',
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
                'a': 'E15hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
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
                'a': 'E15hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E4p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E11hpp',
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
                'a': 'E15hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E15hpp',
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
                'a': 'E15hp',
                'b': 'E17hpp',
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
                'a': 'E17hp',
                'b': 'E17hp',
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
                'a': 'E17hp',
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
                'a': 'E17hp',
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
                'a': 'E17hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E4p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E13hpp',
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
                'a': 'E17hp',
                'b': 'E15hpp',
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
                'a': 'E17hp',
                'b': 'E17hpp',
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
                        'c': '2E3pp',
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
                        'c': '1E3pp',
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
                        'c': '1E4pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E4pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E13hpp',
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
                'b': 'E15hpp',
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
                'b': 'E17hpp',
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
                        'c': '1E3pp',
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
                        'c': '2E4pp',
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
                        'c': '2E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E11hpp',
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
                'b': 'E13hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E15hpp',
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
                'b': 'E17hpp',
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
                        'c': '1E4pp',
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
                        'c': '1E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E13hpp',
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
                'b': 'E15hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E4pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E17hpp',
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
                        'c': '2E2pp',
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
                'a': 'E7hpp',
                'b': 'E11hpp',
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
                'a': 'E7hpp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hpp',
                'b': 'E15hpp',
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
                'b': 'E17hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4pp',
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
                        'c': 'App',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hpp',
                'b': 'E11hpp',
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
                'a': 'E9hpp',
                'b': 'E13hpp',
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
                'a': 'E9hpp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hpp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E4pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hpp',
                'b': 'E11hpp',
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
                'a': 'E11hpp',
                'b': 'E13hpp',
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
                'a': 'E11hpp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hpp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hpp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E4pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hpp',
                'b': 'E15hpp',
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
                'a': 'E13hpp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hpp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hpp',
                'b': 'E17hpp',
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
                'a': 'E17hpp',
                'b': 'E17hpp',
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
        'vector_products': 'rotation/C9h#/clebsch_gordan/products'
    },
    'elements': {
        'count': 36,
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
                'class_id': 'C9',
                'class_label': 'C_9',
                'euler_sign': 1,
                'index': 2,
                'inverse': 16,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(4,9))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,9)))]
                ],
                'order': 18,
                'parity': 1,
                'su2_turn': [1, 9],
                'symbol': 'C_9'
            },
            {
                'bar': 1,
                'base': 1,
                'class_id': 'bC9',
                'class_label': 'bar C_9',
                'euler_sign': -1,
                'index': 3,
                'inverse': 17,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(4,9))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,9)))]
                ],
                'order': 9,
                'parity': 1,
                'su2_turn': [10, 9],
                'symbol': 'bar C_9'
            },
            {
                'bar': 0,
                'base': 2,
                'class_id': 'C92',
                'class_label': 'C_9^2',
                'euler_sign': 1,
                'index': 4,
                'inverse': 14,
                'matrix': [
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,9)))]
                ],
                'order': 9,
                'parity': 1,
                'su2_turn': [2, 9],
                'symbol': 'C_9^2'
            },
            {
                'bar': 1,
                'base': 2,
                'class_id': 'bC92',
                'class_label': 'bar C_9^2',
                'euler_sign': -1,
                'index': 5,
                'inverse': 15,
                'matrix': [
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,9)))]
                ],
                'order': 18,
                'parity': 1,
                'su2_turn': [11, 9],
                'symbol': 'bar C_9^2'
            },
            {
                'bar': 0,
                'base': 3,
                'class_id': 'C3',
                'class_label': 'C_3',
                'euler_sign': 1,
                'index': 6,
                'inverse': 12,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))]
                ],
                'order': 6,
                'parity': 1,
                'su2_turn': [1, 3],
                'symbol': 'C_3'
            },
            {
                'bar': 1,
                'base': 3,
                'class_id': 'bC3',
                'class_label': 'bar C_3',
                'euler_sign': -1,
                'index': 7,
                'inverse': 13,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]
                ],
                'order': 3,
                'parity': 1,
                'su2_turn': [4, 3],
                'symbol': 'bar C_3'
            },
            {
                'bar': 0,
                'base': 4,
                'class_id': 'C94',
                'class_label': 'C_9^4',
                'euler_sign': 1,
                'index': 8,
                'inverse': 10,
                'matrix': [
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,9)))]
                ],
                'order': 9,
                'parity': 1,
                'su2_turn': [4, 9],
                'symbol': 'C_9^4'
            },
            {
                'bar': 1,
                'base': 4,
                'class_id': 'bC94',
                'class_label': 'bar C_9^4',
                'euler_sign': -1,
                'index': 9,
                'inverse': 11,
                'matrix': [
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(2,9)))]
                ],
                'order': 18,
                'parity': 1,
                'su2_turn': [13, 9],
                'symbol': 'bar C_9^4'
            },
            {
                'bar': 0,
                'base': 5,
                'class_id': 'C95',
                'class_label': 'C_9^5',
                'euler_sign': 1,
                'index': 10,
                'inverse': 8,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(2,9))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9)))
                    ]
                ],
                'order': 9,
                'parity': 1,
                'su2_turn': [14, 9],
                'symbol': 'C_9^5'
            },
            {
                'bar': 1,
                'base': 5,
                'class_id': 'bC95',
                'class_label': 'bar C_9^5',
                'euler_sign': -1,
                'index': 11,
                'inverse': 9,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(2,9))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9)))
                    ]
                ],
                'order': 18,
                'parity': 1,
                'su2_turn': [5, 9],
                'symbol': 'bar C_9^5'
            },
            {
                'bar': 0,
                'base': 6,
                'class_id': 'C32',
                'class_label': 'C_3^2',
                'euler_sign': 1,
                'index': 12,
                'inverse': 6,
                'matrix': [
                    [(Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]
                ],
                'order': 6,
                'parity': 1,
                'su2_turn': [5, 3],
                'symbol': 'C_3^2'
            },
            {
                'bar': 1,
                'base': 6,
                'class_id': 'bC32',
                'class_label': 'bar C_3^2',
                'euler_sign': -1,
                'index': 13,
                'inverse': 7,
                'matrix': [
                    [(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,3)))]
                ],
                'order': 3,
                'parity': 1,
                'su2_turn': [2, 3],
                'symbol': 'bar C_3^2'
            },
            {
                'bar': 0,
                'base': 7,
                'class_id': 'C97',
                'class_label': 'C_9^7',
                'euler_sign': 1,
                'index': 14,
                'inverse': 4,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(1,9))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9)))
                    ]
                ],
                'order': 9,
                'parity': 1,
                'su2_turn': [16, 9],
                'symbol': 'C_9^7'
            },
            {
                'bar': 1,
                'base': 7,
                'class_id': 'bC97',
                'class_label': 'bar C_9^7',
                'euler_sign': -1,
                'index': 15,
                'inverse': 5,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(1,9))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9)))
                    ]
                ],
                'order': 18,
                'parity': 1,
                'su2_turn': [7, 9],
                'symbol': 'bar C_9^7'
            },
            {
                'bar': 0,
                'base': 8,
                'class_id': 'C98',
                'class_label': 'C_9^8',
                'euler_sign': 1,
                'index': 16,
                'inverse': 2,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(5,9))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(4,9)))]
                ],
                'order': 18,
                'parity': 1,
                'su2_turn': [17, 9],
                'symbol': 'C_9^8'
            },
            {
                'bar': 1,
                'base': 8,
                'class_id': 'bC98',
                'class_label': 'bar C_9^8',
                'euler_sign': -1,
                'index': 17,
                'inverse': 3,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(5,9))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,9)))]
                ],
                'order': 9,
                'parity': 1,
                'su2_turn': [8, 9],
                'symbol': 'bar C_9^8'
            },
            {
                'bar': 0,
                'base': 9,
                'class_id': 'sh',
                'class_label': 'sigma_h',
                'euler_sign': 1,
                'index': 18,
                'inverse': 19,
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
                'base': 9,
                'class_id': 'bsh',
                'class_label': 'bar sigma_h',
                'euler_sign': -1,
                'index': 19,
                'inverse': 18,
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
                'base': 10,
                'class_id': 'S9',
                'class_label': 'S_9',
                'euler_sign': 1,
                'index': 20,
                'inverse': 34,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(7,36))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(11,36)))]
                ],
                'order': 36,
                'parity': -1,
                'su2_turn': [29, 18],
                'symbol': 'S_9'
            },
            {
                'bar': 1,
                'base': 10,
                'class_id': 'bS9',
                'class_label': 'bar S_9',
                'euler_sign': -1,
                'index': 21,
                'inverse': 35,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(7,36))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(11,36)))]
                ],
                'order': 36,
                'parity': -1,
                'su2_turn': [11, 18],
                'symbol': 'bar S_9'
            },
            {
                'bar': 0,
                'base': 11,
                'class_id': 'S911',
                'class_label': 'S_9^11',
                'euler_sign': 1,
                'index': 22,
                'inverse': 32,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(5,36))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36)))
                    ]
                ],
                'order': 36,
                'parity': -1,
                'su2_turn': [31, 18],
                'symbol': 'S_9^11'
            },
            {
                'bar': 1,
                'base': 11,
                'class_id': 'bS911',
                'class_label': 'bar S_9^11',
                'euler_sign': -1,
                'index': 23,
                'inverse': 33,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(5,36))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36)))
                    ]
                ],
                'order': 36,
                'parity': -1,
                'su2_turn': [13, 18],
                'symbol': 'bar S_9^11'
            },
            {
                'bar': 0,
                'base': 12,
                'class_id': 'S3',
                'class_label': 'S_3',
                'euler_sign': 1,
                'index': 24,
                'inverse': 30,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(1,12))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                    ]
                ],
                'order': 12,
                'parity': -1,
                'su2_turn': [11, 6],
                'symbol': 'S_3'
            },
            {
                'bar': 1,
                'base': 12,
                'class_id': 'bS3',
                'class_label': 'bar S_3',
                'euler_sign': -1,
                'index': 25,
                'inverse': 31,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(1,12))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                    ]
                ],
                'order': 12,
                'parity': -1,
                'su2_turn': [5, 6],
                'symbol': 'bar S_3'
            },
            {
                'bar': 0,
                'base': 13,
                'class_id': 'S913',
                'class_label': 'S_9^13',
                'euler_sign': 1,
                'index': 26,
                'inverse': 28,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(1,36))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36)))
                    ]
                ],
                'order': 36,
                'parity': -1,
                'su2_turn': [35, 18],
                'symbol': 'S_9^13'
            },
            {
                'bar': 1,
                'base': 13,
                'class_id': 'bS913',
                'class_label': 'bar S_9^13',
                'euler_sign': -1,
                'index': 27,
                'inverse': 29,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(1,36))), Rational(0,1)],
                    [
                        Rational(0,1),
                        (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36)))
                    ]
                ],
                'order': 36,
                'parity': -1,
                'su2_turn': [17, 18],
                'symbol': 'bar S_9^13'
            },
            {
                'bar': 0,
                'base': 14,
                'class_id': 'S95',
                'class_label': 'S_9^5',
                'euler_sign': 1,
                'index': 28,
                'inverse': 26,
                'matrix': [
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,36)))]
                ],
                'order': 36,
                'parity': -1,
                'su2_turn': [1, 18],
                'symbol': 'S_9^5'
            },
            {
                'bar': 1,
                'base': 14,
                'class_id': 'bS95',
                'class_label': 'bar S_9^5',
                'euler_sign': -1,
                'index': 29,
                'inverse': 27,
                'matrix': [
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,36)))]
                ],
                'order': 36,
                'parity': -1,
                'su2_turn': [19, 18],
                'symbol': 'bar S_9^5'
            },
            {
                'bar': 0,
                'base': 15,
                'class_id': 'S35',
                'class_label': 'S_3^5',
                'euler_sign': 1,
                'index': 30,
                'inverse': 24,
                'matrix': [
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,12)))]
                ],
                'order': 12,
                'parity': -1,
                'su2_turn': [1, 6],
                'symbol': 'S_3^5'
            },
            {
                'bar': 1,
                'base': 15,
                'class_id': 'bS35',
                'class_label': 'bar S_3^5',
                'euler_sign': -1,
                'index': 31,
                'inverse': 25,
                'matrix': [
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,12)))]
                ],
                'order': 12,
                'parity': -1,
                'su2_turn': [7, 6],
                'symbol': 'bar S_3^5'
            },
            {
                'bar': 0,
                'base': 16,
                'class_id': 'S97',
                'class_label': 'S_9^7',
                'euler_sign': 1,
                'index': 32,
                'inverse': 22,
                'matrix': [
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,36)))]
                ],
                'order': 36,
                'parity': -1,
                'su2_turn': [5, 18],
                'symbol': 'S_9^7'
            },
            {
                'bar': 1,
                'base': 16,
                'class_id': 'bS97',
                'class_label': 'bar S_9^7',
                'euler_sign': -1,
                'index': 33,
                'inverse': 23,
                'matrix': [
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,36)))]
                ],
                'order': 36,
                'parity': -1,
                'su2_turn': [23, 18],
                'symbol': 'bar S_9^7'
            },
            {
                'bar': 0,
                'base': 17,
                'class_id': 'S917',
                'class_label': 'S_9^17',
                'euler_sign': 1,
                'index': 34,
                'inverse': 20,
                'matrix': [
                    [(Rational(-1,1)*exp(2*pi*I*Rational(11,36))), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(7,36)))]
                ],
                'order': 36,
                'parity': -1,
                'su2_turn': [7, 18],
                'symbol': 'S_9^17'
            },
            {
                'bar': 1,
                'base': 17,
                'class_id': 'bS917',
                'class_label': 'bar S_9^17',
                'euler_sign': -1,
                'index': 35,
                'inverse': 21,
                'matrix': [
                    [(Rational(1,1)*exp(2*pi*I*Rational(11,36))), Rational(0,1)],
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(7,36)))]
                ],
                'order': 36,
                'parity': -1,
                'su2_turn': [25, 18],
                'symbol': 'bar S_9^17'
            }
        ],
        'multiplication_table': [
            [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
            [1, 0, 3, 2, 5, 4, 7, 6, 9, 8, 11, 10, 13, 12, 15, 14, 17, 16, 19, 18, 21, 20, 23, 22, 25, 24, 27, 26, 29, 28, 31, 30, 33, 32, 35, 34],
            [2, 3, 4, 5, 6, 7, 8, 9, 11, 10, 12, 13, 14, 15, 16, 17, 0, 1, 21, 20, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 18, 19],
            [3, 2, 5, 4, 7, 6, 9, 8, 10, 11, 13, 12, 15, 14, 17, 16, 1, 0, 20, 21, 23, 22, 25, 24, 27, 26, 29, 28, 31, 30, 33, 32, 35, 34, 19, 18],
            [4, 5, 6, 7, 8, 9, 11, 10, 13, 12, 14, 15, 16, 17, 0, 1, 2, 3, 23, 22, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 18, 19, 21, 20],
            [5, 4, 7, 6, 9, 8, 10, 11, 12, 13, 15, 14, 17, 16, 1, 0, 3, 2, 22, 23, 25, 24, 27, 26, 29, 28, 31, 30, 33, 32, 35, 34, 19, 18, 20, 21],
            [6, 7, 8, 9, 11, 10, 13, 12, 15, 14, 16, 17, 0, 1, 2, 3, 4, 5, 25, 24, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 18, 19, 21, 20, 23, 22],
            [7, 6, 9, 8, 10, 11, 12, 13, 14, 15, 17, 16, 1, 0, 3, 2, 5, 4, 24, 25, 27, 26, 29, 28, 31, 30, 33, 32, 35, 34, 19, 18, 20, 21, 22, 23],
            [8, 9, 11, 10, 13, 12, 15, 14, 17, 16, 0, 1, 2, 3, 4, 5, 6, 7, 27, 26, 28, 29, 30, 31, 32, 33, 34, 35, 18, 19, 21, 20, 23, 22, 25, 24],
            [9, 8, 10, 11, 12, 13, 14, 15, 16, 17, 1, 0, 3, 2, 5, 4, 7, 6, 26, 27, 29, 28, 31, 30, 33, 32, 35, 34, 19, 18, 20, 21, 22, 23, 24, 25],
            [10, 11, 12, 13, 14, 15, 16, 17, 0, 1, 3, 2, 5, 4, 7, 6, 9, 8, 28, 29, 31, 30, 33, 32, 35, 34, 19, 18, 20, 21, 22, 23, 24, 25, 26, 27],
            [11, 10, 13, 12, 15, 14, 17, 16, 1, 0, 2, 3, 4, 5, 6, 7, 8, 9, 29, 28, 30, 31, 32, 33, 34, 35, 18, 19, 21, 20, 23, 22, 25, 24, 27, 26],
            [12, 13, 14, 15, 16, 17, 0, 1, 2, 3, 5, 4, 7, 6, 9, 8, 10, 11, 30, 31, 33, 32, 35, 34, 19, 18, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29],
            [13, 12, 15, 14, 17, 16, 1, 0, 3, 2, 4, 5, 6, 7, 8, 9, 11, 10, 31, 30, 32, 33, 34, 35, 18, 19, 21, 20, 23, 22, 25, 24, 27, 26, 29, 28],
            [14, 15, 16, 17, 0, 1, 2, 3, 4, 5, 7, 6, 9, 8, 10, 11, 12, 13, 32, 33, 35, 34, 19, 18, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31],
            [15, 14, 17, 16, 1, 0, 3, 2, 5, 4, 6, 7, 8, 9, 11, 10, 13, 12, 33, 32, 34, 35, 18, 19, 21, 20, 23, 22, 25, 24, 27, 26, 29, 28, 31, 30],
            [16, 17, 0, 1, 2, 3, 4, 5, 6, 7, 9, 8, 10, 11, 12, 13, 14, 15, 34, 35, 19, 18, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33],
            [17, 16, 1, 0, 3, 2, 5, 4, 7, 6, 8, 9, 11, 10, 13, 12, 15, 14, 35, 34, 18, 19, 21, 20, 23, 22, 25, 24, 27, 26, 29, 28, 31, 30, 33, 32],
            [18, 19, 21, 20, 23, 22, 25, 24, 27, 26, 28, 29, 30, 31, 32, 33, 34, 35, 1, 0, 2, 3, 4, 5, 6, 7, 8, 9, 11, 10, 13, 12, 15, 14, 17, 16],
            [19, 18, 20, 21, 22, 23, 24, 25, 26, 27, 29, 28, 31, 30, 33, 32, 35, 34, 0, 1, 3, 2, 5, 4, 7, 6, 9, 8, 10, 11, 12, 13, 14, 15, 16, 17],
            [20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 31, 30, 33, 32, 35, 34, 19, 18, 2, 3, 5, 4, 7, 6, 9, 8, 10, 11, 12, 13, 14, 15, 16, 17, 0, 1],
            [21, 20, 23, 22, 25, 24, 27, 26, 29, 28, 30, 31, 32, 33, 34, 35, 18, 19, 3, 2, 4, 5, 6, 7, 8, 9, 11, 10, 13, 12, 15, 14, 17, 16, 1, 0],
            [22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 33, 32, 35, 34, 19, 18, 20, 21, 4, 5, 7, 6, 9, 8, 10, 11, 12, 13, 14, 15, 16, 17, 0, 1, 2, 3],
            [23, 22, 25, 24, 27, 26, 29, 28, 31, 30, 32, 33, 34, 35, 18, 19, 21, 20, 5, 4, 6, 7, 8, 9, 11, 10, 13, 12, 15, 14, 17, 16, 1, 0, 3, 2],
            [24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 35, 34, 19, 18, 20, 21, 22, 23, 6, 7, 9, 8, 10, 11, 12, 13, 14, 15, 16, 17, 0, 1, 2, 3, 4, 5],
            [25, 24, 27, 26, 29, 28, 31, 30, 33, 32, 34, 35, 18, 19, 21, 20, 23, 22, 7, 6, 8, 9, 11, 10, 13, 12, 15, 14, 17, 16, 1, 0, 3, 2, 5, 4],
            [26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 19, 18, 20, 21, 22, 23, 24, 25, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 0, 1, 2, 3, 4, 5, 6, 7],
            [27, 26, 29, 28, 31, 30, 33, 32, 35, 34, 18, 19, 21, 20, 23, 22, 25, 24, 9, 8, 11, 10, 13, 12, 15, 14, 17, 16, 1, 0, 3, 2, 5, 4, 7, 6],
            [28, 29, 30, 31, 32, 33, 34, 35, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 11, 10, 12, 13, 14, 15, 16, 17, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
            [29, 28, 31, 30, 33, 32, 35, 34, 19, 18, 21, 20, 23, 22, 25, 24, 27, 26, 10, 11, 13, 12, 15, 14, 17, 16, 1, 0, 3, 2, 5, 4, 7, 6, 9, 8],
            [30, 31, 32, 33, 34, 35, 18, 19, 21, 20, 22, 23, 24, 25, 26, 27, 28, 29, 13, 12, 14, 15, 16, 17, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 10],
            [31, 30, 33, 32, 35, 34, 19, 18, 20, 21, 23, 22, 25, 24, 27, 26, 29, 28, 12, 13, 15, 14, 17, 16, 1, 0, 3, 2, 5, 4, 7, 6, 9, 8, 10, 11],
            [32, 33, 34, 35, 18, 19, 21, 20, 23, 22, 24, 25, 26, 27, 28, 29, 30, 31, 15, 14, 16, 17, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 10, 13, 12],
            [33, 32, 35, 34, 19, 18, 20, 21, 22, 23, 25, 24, 27, 26, 29, 28, 31, 30, 14, 15, 17, 16, 1, 0, 3, 2, 5, 4, 7, 6, 9, 8, 10, 11, 12, 13],
            [34, 35, 18, 19, 21, 20, 23, 22, 25, 24, 26, 27, 28, 29, 30, 31, 32, 33, 17, 16, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 10, 13, 12, 15, 14],
            [35, 34, 19, 18, 20, 21, 22, 23, 24, 25, 27, 26, 29, 28, 31, 30, 33, 32, 16, 17, 1, 0, 3, 2, 5, 4, 7, 6, 9, 8, 10, 11, 12, 13, 14, 15]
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
            '1E3p',
            '2E3p',
            '1E4p',
            '2E4p',
            'App',
            '1E1pp',
            '2E1pp',
            '1E2pp',
            '2E2pp',
            '1E3pp',
            '2E3pp',
            '1E4pp',
            '2E4pp',
            'E1hp',
            'E3hp',
            'E5hp',
            'E7hp',
            'E9hp',
            'E11hp',
            'E13hp',
            'E15hp',
            'E17hp',
            'E1hpp',
            'E3hpp',
            'E5hpp',
            'E7hpp',
            'E9hpp',
            'E11hpp',
            'E13hpp',
            'E15hpp',
            'E17hpp'
        ],
        'kind': 'table',
        'n_irreps': 36,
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
                'b': 'E11hp',
                'diagonal': False,
                'display': "E_11/2'",
                'terms': [{'irrep': 'E11hp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E13hp',
                'diagonal': False,
                'display': "E_13/2'",
                'terms': [{'irrep': 'E13hp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E15hp',
                'diagonal': False,
                'display': "E_15/2'",
                'terms': [{'irrep': 'E15hp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E17hp',
                'diagonal': False,
                'display': "E_17/2'",
                'terms': [{'irrep': 'E17hp', 'mult': 1}]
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
                'a': 'Ap',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "E_11/2''",
                'terms': [{'irrep': 'E11hpp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "E_13/2''",
                'terms': [{'irrep': 'E13hpp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "E_15/2''",
                'terms': [{'irrep': 'E15hpp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "E_17/2''",
                'terms': [{'irrep': 'E17hpp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_15/2'",
                'terms': [{'irrep': 'E15hp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_17/2'",
                'terms': [{'irrep': 'E17hp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_11/2'",
                'terms': [{'irrep': 'E11hp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_13/2'",
                'terms': [{'irrep': 'E13hp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E11hp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E13hp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E15hp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E17hp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_17/2''",
                'terms': [{'irrep': 'E17hpp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_13/2''",
                'terms': [{'irrep': 'E13hpp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_15/2''",
                'terms': [{'irrep': 'E15hpp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_11/2''",
                'terms': [{'irrep': 'E11hpp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_17/2'",
                'terms': [{'irrep': 'E17hp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_13/2'",
                'terms': [{'irrep': 'E13hp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_15/2'",
                'terms': [{'irrep': 'E15hp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_11/2'",
                'terms': [{'irrep': 'E11hp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E11hp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E13hp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E15hp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E17hp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_15/2''",
                'terms': [{'irrep': 'E15hpp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_17/2''",
                'terms': [{'irrep': 'E17hpp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_11/2''",
                'terms': [{'irrep': 'E11hpp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_13/2''",
                'terms': [{'irrep': 'E13hpp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E17hpp',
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
                'display': "E_13/2'",
                'terms': [{'irrep': 'E13hp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E11hp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E13hp',
                'diagonal': False,
                'display': "E_17/2'",
                'terms': [{'irrep': 'E17hp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E15hp',
                'diagonal': False,
                'display': "E_11/2'",
                'terms': [{'irrep': 'E11hp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E17hp',
                'diagonal': False,
                'display': "E_15/2'",
                'terms': [{'irrep': 'E15hp', 'mult': 1}]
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
                'display': "E_11/2''",
                'terms': [{'irrep': 'E11hpp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "E_15/2''",
                'terms': [{'irrep': 'E15hpp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "E_17/2''",
                'terms': [{'irrep': 'E17hpp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "E_13/2''",
                'terms': [{'irrep': 'E13hpp', 'mult': 1}]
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
                'display': "E_11/2'",
                'terms': [{'irrep': 'E11hp', 'mult': 1}]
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
                'b': 'E11hp',
                'diagonal': False,
                'display': "E_15/2'",
                'terms': [{'irrep': 'E15hp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E13hp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E15hp',
                'diagonal': False,
                'display': "E_17/2'",
                'terms': [{'irrep': 'E17hp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E17hp',
                'diagonal': False,
                'display': "E_13/2'",
                'terms': [{'irrep': 'E13hp', 'mult': 1}]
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
                'display': "E_13/2''",
                'terms': [{'irrep': 'E13hpp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "E_17/2''",
                'terms': [{'irrep': 'E17hpp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "E_11/2''",
                'terms': [{'irrep': 'E11hpp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "E_15/2''",
                'terms': [{'irrep': 'E15hpp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_11/2'",
                'terms': [{'irrep': 'E11hp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_15/2'",
                'terms': [{'irrep': 'E15hp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_17/2'",
                'terms': [{'irrep': 'E17hp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E11hp',
                'diagonal': False,
                'display': "E_13/2'",
                'terms': [{'irrep': 'E13hp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E13hp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E15hp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E17hp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_13/2''",
                'terms': [{'irrep': 'E13hpp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_17/2''",
                'terms': [{'irrep': 'E17hpp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_15/2''",
                'terms': [{'irrep': 'E15hpp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "E_11/2''",
                'terms': [{'irrep': 'E11hpp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_13/2'",
                'terms': [{'irrep': 'E13hp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_17/2'",
                'terms': [{'irrep': 'E17hp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_15/2'",
                'terms': [{'irrep': 'E15hp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E11hp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E13hp',
                'diagonal': False,
                'display': "E_11/2'",
                'terms': [{'irrep': 'E11hp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E15hp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E17hp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_11/2''",
                'terms': [{'irrep': 'E11hpp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_15/2''",
                'terms': [{'irrep': 'E15hpp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_17/2''",
                'terms': [{'irrep': 'E17hpp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "E_13/2''",
                'terms': [{'irrep': 'E13hpp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_13/2'",
                'terms': [{'irrep': 'E13hp', 'mult': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_17/2'",
                'terms': [{'irrep': 'E17hp', 'mult': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E11hp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E13hp',
                'diagonal': False,
                'display': "E_15/2'",
                'terms': [{'irrep': 'E15hp', 'mult': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E15hp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E17hp',
                'diagonal': False,
                'display': "E_11/2'",
                'terms': [{'irrep': 'E11hp', 'mult': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_11/2''",
                'terms': [{'irrep': 'E11hpp', 'mult': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_15/2''",
                'terms': [{'irrep': 'E15hpp', 'mult': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "E_17/2''",
                'terms': [{'irrep': 'E17hpp', 'mult': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "E_13/2''",
                'terms': [{'irrep': 'E13hpp', 'mult': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_11/2'",
                'terms': [{'irrep': 'E11hp', 'mult': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_15/2'",
                'terms': [{'irrep': 'E15hp', 'mult': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E11hp',
                'diagonal': False,
                'display': "E_17/2'",
                'terms': [{'irrep': 'E17hp', 'mult': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E13hp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E15hp',
                'diagonal': False,
                'display': "E_13/2'",
                'terms': [{'irrep': 'E13hp', 'mult': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E17hp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_13/2''",
                'terms': [{'irrep': 'E13hpp', 'mult': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_17/2''",
                'terms': [{'irrep': 'E17hpp', 'mult': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "E_15/2''",
                'terms': [{'irrep': 'E15hpp', 'mult': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "E_11/2''",
                'terms': [{'irrep': 'E11hpp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_17/2''",
                'terms': [{'irrep': 'E17hpp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_15/2''",
                'terms': [{'irrep': 'E15hpp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_13/2''",
                'terms': [{'irrep': 'E13hpp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_11/2''",
                'terms': [{'irrep': 'E11hpp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E11hp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E13hp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E15hp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E17hp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_17/2'",
                'terms': [{'irrep': 'E17hp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_15/2'",
                'terms': [{'irrep': 'E15hp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_13/2'",
                'terms': [{'irrep': 'E13hp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_11/2'",
                'terms': [{'irrep': 'E11hp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': 'E17hpp',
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
                'display': "E_11/2''",
                'terms': [{'irrep': 'E11hpp', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E11hp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E13hp',
                'diagonal': False,
                'display': "E_15/2''",
                'terms': [{'irrep': 'E15hpp', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E15hp',
                'diagonal': False,
                'display': "E_13/2''",
                'terms': [{'irrep': 'E13hpp', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E17hp',
                'diagonal': False,
                'display': "E_17/2''",
                'terms': [{'irrep': 'E17hpp', 'mult': 1}]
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
                'a': '1E1pp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "E_13/2'",
                'terms': [{'irrep': 'E13hp', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "E_11/2'",
                'terms': [{'irrep': 'E11hp', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "E_17/2'",
                'terms': [{'irrep': 'E17hp', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "E_15/2'",
                'terms': [{'irrep': 'E15hp', 'mult': 1}]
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
                'b': 'E11hp',
                'diagonal': False,
                'display': "E_13/2''",
                'terms': [{'irrep': 'E13hpp', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E13hp',
                'diagonal': False,
                'display': "E_11/2''",
                'terms': [{'irrep': 'E11hpp', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E15hp',
                'diagonal': False,
                'display': "E_17/2''",
                'terms': [{'irrep': 'E17hpp', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E17hp',
                'diagonal': False,
                'display': "E_15/2''",
                'terms': [{'irrep': 'E15hpp', 'mult': 1}]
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
                'display': "E_11/2'",
                'terms': [{'irrep': 'E11hp', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "E_15/2'",
                'terms': [{'irrep': 'E15hp', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "E_13/2'",
                'terms': [{'irrep': 'E13hp', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "E_17/2'",
                'terms': [{'irrep': 'E17hp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_13/2''",
                'terms': [{'irrep': 'E13hpp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_17/2''",
                'terms': [{'irrep': 'E17hpp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_15/2''",
                'terms': [{'irrep': 'E15hpp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E11hp',
                'diagonal': False,
                'display': "E_11/2''",
                'terms': [{'irrep': 'E11hpp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E13hp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E15hp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E17hp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_15/2'",
                'terms': [{'irrep': 'E15hp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_11/2'",
                'terms': [{'irrep': 'E11hp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_17/2'",
                'terms': [{'irrep': 'E17hp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_13/2'",
                'terms': [{'irrep': 'E13hp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_15/2''",
                'terms': [{'irrep': 'E15hpp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_11/2''",
                'terms': [{'irrep': 'E11hpp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_17/2''",
                'terms': [{'irrep': 'E17hpp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_13/2''",
                'terms': [{'irrep': 'E13hpp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E11hp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E13hp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E15hp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E17hp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_13/2'",
                'terms': [{'irrep': 'E13hp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_17/2'",
                'terms': [{'irrep': 'E17hp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_15/2'",
                'terms': [{'irrep': 'E15hp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "E_11/2'",
                'terms': [{'irrep': 'E11hp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_11/2''",
                'terms': [{'irrep': 'E11hpp', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_15/2''",
                'terms': [{'irrep': 'E15hpp', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E11hp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E13hp',
                'diagonal': False,
                'display': "E_17/2''",
                'terms': [{'irrep': 'E17hpp', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E15hp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E17hp',
                'diagonal': False,
                'display': "E_13/2''",
                'terms': [{'irrep': 'E13hpp', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_13/2'",
                'terms': [{'irrep': 'E13hp', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "E_17/2'",
                'terms': [{'irrep': 'E17hp', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "E_15/2'",
                'terms': [{'irrep': 'E15hp', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "E_11/2'",
                'terms': [{'irrep': 'E11hp', 'mult': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_13/2''",
                'terms': [{'irrep': 'E13hpp', 'mult': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E11hp',
                'diagonal': False,
                'display': "E_17/2''",
                'terms': [{'irrep': 'E17hpp', 'mult': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E13hp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E15hp',
                'diagonal': False,
                'display': "E_15/2''",
                'terms': [{'irrep': 'E15hpp', 'mult': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E17hp',
                'diagonal': False,
                'display': "E_11/2''",
                'terms': [{'irrep': 'E11hpp', 'mult': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_11/2'",
                'terms': [{'irrep': 'E11hp', 'mult': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_15/2'",
                'terms': [{'irrep': 'E15hp', 'mult': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "E_17/2'",
                'terms': [{'irrep': 'E17hp', 'mult': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "E_13/2'",
                'terms': [{'irrep': 'E13hp', 'mult': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_13/2''",
                'terms': [{'irrep': 'E13hpp', 'mult': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_17/2''",
                'terms': [{'irrep': 'E17hpp', 'mult': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E11hp',
                'diagonal': False,
                'display': "E_15/2''",
                'terms': [{'irrep': 'E15hpp', 'mult': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E13hp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E15hp',
                'diagonal': False,
                'display': "E_11/2''",
                'terms': [{'irrep': 'E11hpp', 'mult': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E17hp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_11/2'",
                'terms': [{'irrep': 'E11hp', 'mult': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_15/2'",
                'terms': [{'irrep': 'E15hp', 'mult': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_17/2'",
                'terms': [{'irrep': 'E17hp', 'mult': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "E_13/2'",
                'terms': [{'irrep': 'E13hp', 'mult': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E1hp',
                'diagonal': False,
                'display': "E_11/2''",
                'terms': [{'irrep': 'E11hpp', 'mult': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E3hp',
                'diagonal': False,
                'display': "E_7/2''",
                'terms': [{'irrep': 'E7hpp', 'mult': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E5hp',
                'diagonal': False,
                'display': "E_15/2''",
                'terms': [{'irrep': 'E15hpp', 'mult': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E7hp',
                'diagonal': False,
                'display': "E_3/2''",
                'terms': [{'irrep': 'E3hpp', 'mult': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E9hp',
                'diagonal': False,
                'display': "E_17/2''",
                'terms': [{'irrep': 'E17hpp', 'mult': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E11hp',
                'diagonal': False,
                'display': "E_1/2''",
                'terms': [{'irrep': 'E1hpp', 'mult': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E13hp',
                'diagonal': False,
                'display': "E_13/2''",
                'terms': [{'irrep': 'E13hpp', 'mult': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E15hp',
                'diagonal': False,
                'display': "E_5/2''",
                'terms': [{'irrep': 'E5hpp', 'mult': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E17hp',
                'diagonal': False,
                'display': "E_9/2''",
                'terms': [{'irrep': 'E9hpp', 'mult': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "E_9/2'",
                'terms': [{'irrep': 'E9hp', 'mult': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "E_13/2'",
                'terms': [{'irrep': 'E13hp', 'mult': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "E_5/2'",
                'terms': [{'irrep': 'E5hp', 'mult': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "E_17/2'",
                'terms': [{'irrep': 'E17hp', 'mult': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "E_1/2'",
                'terms': [{'irrep': 'E1hp', 'mult': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "E_15/2'",
                'terms': [{'irrep': 'E15hp', 'mult': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "E_3/2'",
                'terms': [{'irrep': 'E3hp', 'mult': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "E_11/2'",
                'terms': [{'irrep': 'E11hp', 'mult': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "E_7/2'",
                'terms': [{'irrep': 'E7hp', 'mult': 1}]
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
                'display': "1E_3''",
                'terms': [{'irrep': '1E3pp', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E7hp',
                'diagonal': False,
                'display': "2E_3''",
                'terms': [{'irrep': '2E3pp', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E9hp',
                'diagonal': False,
                'display': "2E_4''",
                'terms': [{'irrep': '2E4pp', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E11hp',
                'diagonal': False,
                'display': "1E_4''",
                'terms': [{'irrep': '1E4pp', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E13hp',
                'diagonal': False,
                'display': "2E_2''",
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E15hp',
                'diagonal': False,
                'display': "1E_2''",
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E17hp',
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
                'display': "1E_4'",
                'terms': [{'irrep': '1E4p', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "2E_4'",
                'terms': [{'irrep': '2E4p', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "2E_3'",
                'terms': [{'irrep': '2E3p', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "1E_3'",
                'terms': [{'irrep': '1E3p', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': 'E3hp',
                'antisymmetric': [],
                'b': 'E3hp',
                'diagonal': True,
                'display': "2E_3''",
                'symmetric': [{'irrep': '2E3pp', 'mult': 1}],
                'terms': [{'irrep': '2E3pp', 'mult': 1}]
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
                'display': "1E_4''",
                'terms': [{'irrep': '1E4pp', 'mult': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E9hp',
                'diagonal': False,
                'display': "1E_3''",
                'terms': [{'irrep': '1E3pp', 'mult': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E11hp',
                'diagonal': False,
                'display': "1E_2''",
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E13hp',
                'diagonal': False,
                'display': "2E_4''",
                'terms': [{'irrep': '2E4pp', 'mult': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E15hp',
                'diagonal': False,
                'display': "A''",
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E17hp',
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
                'display': "2E_4'",
                'terms': [{'irrep': '2E4p', 'mult': 1}]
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
                'display': "1E_3'",
                'terms': [{'irrep': '1E3p', 'mult': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "1E_4'",
                'terms': [{'irrep': '1E4p', 'mult': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "2E_3'",
                'terms': [{'irrep': '2E3p', 'mult': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': 'E5hp',
                'antisymmetric': [],
                'b': 'E5hp',
                'diagonal': True,
                'display': "2E_4''",
                'symmetric': [{'irrep': '2E4pp', 'mult': 1}],
                'terms': [{'irrep': '2E4pp', 'mult': 1}]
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
                'display': "2E_2''",
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E11hp',
                'diagonal': False,
                'display': "2E_3''",
                'terms': [{'irrep': '2E3pp', 'mult': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E13hp',
                'diagonal': False,
                'display': "A''",
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E15hp',
                'diagonal': False,
                'display': "1E_4''",
                'terms': [{'irrep': '1E4pp', 'mult': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E17hp',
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
                'display': "1E_4'",
                'terms': [{'irrep': '1E4p', 'mult': 1}]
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
                'display': "2E_3'",
                'terms': [{'irrep': '2E3p', 'mult': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "2E_2'",
                'terms': [{'irrep': '2E2p', 'mult': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "2E_4'",
                'terms': [{'irrep': '2E4p', 'mult': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "1E_3'",
                'terms': [{'irrep': '1E3p', 'mult': 1}]
            },
            {
                'a': 'E7hp',
                'antisymmetric': [],
                'b': 'E7hp',
                'diagonal': True,
                'display': "1E_2''",
                'symmetric': [{'irrep': '1E2pp', 'mult': 1}],
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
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
                'b': 'E11hp',
                'diagonal': False,
                'display': "A''",
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E13hp',
                'diagonal': False,
                'display': "1E_3''",
                'terms': [{'irrep': '1E3pp', 'mult': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E15hp',
                'diagonal': False,
                'display': "2E_2''",
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E17hp',
                'diagonal': False,
                'display': "2E_4''",
                'terms': [{'irrep': '2E4pp', 'mult': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "2E_4'",
                'terms': [{'irrep': '2E4p', 'mult': 1}]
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
                'display': "1E_3'",
                'terms': [{'irrep': '1E3p', 'mult': 1}]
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
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "1E_2'",
                'terms': [{'irrep': '1E2p', 'mult': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "1E_4'",
                'terms': [{'irrep': '1E4p', 'mult': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "2E_3'",
                'terms': [{'irrep': '2E3p', 'mult': 1}]
            },
            {
                'a': 'E9hp',
                'antisymmetric': [],
                'b': 'E9hp',
                'diagonal': True,
                'display': "A''",
                'symmetric': [{'irrep': 'App', 'mult': 1}],
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E11hp',
                'diagonal': False,
                'display': "2E_1''",
                'terms': [{'irrep': '2E1pp', 'mult': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E13hp',
                'diagonal': False,
                'display': "1E_2''",
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E15hp',
                'diagonal': False,
                'display': "2E_3''",
                'terms': [{'irrep': '2E3pp', 'mult': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E17hp',
                'diagonal': False,
                'display': "1E_4''",
                'terms': [{'irrep': '1E4pp', 'mult': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "1E_4'",
                'terms': [{'irrep': '1E4p', 'mult': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "2E_3'",
                'terms': [{'irrep': '2E3p', 'mult': 1}]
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
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "A'",
                'terms': [{'irrep': 'Ap', 'mult': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "2E_2'",
                'terms': [{'irrep': '2E2p', 'mult': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "1E_3'",
                'terms': [{'irrep': '1E3p', 'mult': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "2E_4'",
                'terms': [{'irrep': '2E4p', 'mult': 1}]
            },
            {
                'a': 'E11hp',
                'antisymmetric': [],
                'b': 'E11hp',
                'diagonal': True,
                'display': "2E_2''",
                'symmetric': [{'irrep': '2E2pp', 'mult': 1}],
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E13hp',
                'diagonal': False,
                'display': "1E_1''",
                'terms': [{'irrep': '1E1pp', 'mult': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E15hp',
                'diagonal': False,
                'display': "2E_4''",
                'terms': [{'irrep': '2E4pp', 'mult': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E17hp',
                'diagonal': False,
                'display': "1E_3''",
                'terms': [{'irrep': '1E3pp', 'mult': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "1E_3'",
                'terms': [{'irrep': '1E3p', 'mult': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "2E_4'",
                'terms': [{'irrep': '2E4p', 'mult': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "2E_2'",
                'terms': [{'irrep': '2E2p', 'mult': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "A'",
                'terms': [{'irrep': 'Ap', 'mult': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "2E_3'",
                'terms': [{'irrep': '2E3p', 'mult': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "1E_2'",
                'terms': [{'irrep': '1E2p', 'mult': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "1E_4'",
                'terms': [{'irrep': '1E4p', 'mult': 1}]
            },
            {
                'a': 'E13hp',
                'antisymmetric': [],
                'b': 'E13hp',
                'diagonal': True,
                'display': "1E_4''",
                'symmetric': [{'irrep': '1E4pp', 'mult': 1}],
                'terms': [{'irrep': '1E4pp', 'mult': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E15hp',
                'diagonal': False,
                'display': "2E_1''",
                'terms': [{'irrep': '2E1pp', 'mult': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E17hp',
                'diagonal': False,
                'display': "2E_3''",
                'terms': [{'irrep': '2E3pp', 'mult': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "2E_3'",
                'terms': [{'irrep': '2E3p', 'mult': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "1E_4'",
                'terms': [{'irrep': '1E4p', 'mult': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "1E_2'",
                'terms': [{'irrep': '1E2p', 'mult': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "1E_3'",
                'terms': [{'irrep': '1E3p', 'mult': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "A'",
                'terms': [{'irrep': 'Ap', 'mult': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "2E_4'",
                'terms': [{'irrep': '2E4p', 'mult': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "2E_2'",
                'terms': [{'irrep': '2E2p', 'mult': 1}]
            },
            {
                'a': 'E15hp',
                'antisymmetric': [],
                'b': 'E15hp',
                'diagonal': True,
                'display': "1E_3''",
                'symmetric': [{'irrep': '1E3pp', 'mult': 1}],
                'terms': [{'irrep': '1E3pp', 'mult': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E17hp',
                'diagonal': False,
                'display': "1E_1''",
                'terms': [{'irrep': '1E1pp', 'mult': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "1E_3'",
                'terms': [{'irrep': '1E3p', 'mult': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "2E_4'",
                'terms': [{'irrep': '2E4p', 'mult': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "2E_3'",
                'terms': [{'irrep': '2E3p', 'mult': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "2E_2'",
                'terms': [{'irrep': '2E2p', 'mult': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "1E_4'",
                'terms': [{'irrep': '1E4p', 'mult': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "A'",
                'terms': [{'irrep': 'Ap', 'mult': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "1E_2'",
                'terms': [{'irrep': '1E2p', 'mult': 1}]
            },
            {
                'a': 'E17hp',
                'antisymmetric': [],
                'b': 'E17hp',
                'diagonal': True,
                'display': "2E_1''",
                'symmetric': [{'irrep': '2E1pp', 'mult': 1}],
                'terms': [{'irrep': '2E1pp', 'mult': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E1hpp',
                'diagonal': False,
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E3hpp',
                'diagonal': False,
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E5hpp',
                'diagonal': False,
                'display': "2E_3'",
                'terms': [{'irrep': '2E3p', 'mult': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "1E_3'",
                'terms': [{'irrep': '1E3p', 'mult': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "1E_4'",
                'terms': [{'irrep': '1E4p', 'mult': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "2E_4'",
                'terms': [{'irrep': '2E4p', 'mult': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "1E_2'",
                'terms': [{'irrep': '1E2p', 'mult': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "2E_2'",
                'terms': [{'irrep': '2E2p', 'mult': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E17hpp',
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
                'display': "2E_3''",
                'terms': [{'irrep': '2E3pp', 'mult': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E7hpp',
                'diagonal': False,
                'display': "1E_3''",
                'terms': [{'irrep': '1E3pp', 'mult': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "1E_4''",
                'terms': [{'irrep': '1E4pp', 'mult': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "2E_4''",
                'terms': [{'irrep': '2E4pp', 'mult': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "1E_2''",
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "2E_2''",
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "A''",
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': 'E3hpp',
                'antisymmetric': [],
                'b': 'E3hpp',
                'diagonal': True,
                'display': "1E_3''",
                'symmetric': [{'irrep': '1E3pp', 'mult': 1}],
                'terms': [{'irrep': '1E3pp', 'mult': 1}]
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
                'display': "2E_4''",
                'terms': [{'irrep': '2E4pp', 'mult': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "2E_3''",
                'terms': [{'irrep': '2E3pp', 'mult': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "2E_2''",
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "1E_4''",
                'terms': [{'irrep': '1E4pp', 'mult': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "A''",
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "1E_2''",
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': 'E5hpp',
                'antisymmetric': [],
                'b': 'E5hpp',
                'diagonal': True,
                'display': "1E_4''",
                'symmetric': [{'irrep': '1E4pp', 'mult': 1}],
                'terms': [{'irrep': '1E4pp', 'mult': 1}]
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
                'display': "1E_2''",
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "1E_3''",
                'terms': [{'irrep': '1E3pp', 'mult': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "A''",
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "2E_4''",
                'terms': [{'irrep': '2E4pp', 'mult': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "2E_2''",
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': 'E7hpp',
                'antisymmetric': [],
                'b': 'E7hpp',
                'diagonal': True,
                'display': "2E_2''",
                'symmetric': [{'irrep': '2E2pp', 'mult': 1}],
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E9hpp',
                'diagonal': False,
                'display': "2E_1''",
                'terms': [{'irrep': '2E1pp', 'mult': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "A''",
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "2E_3''",
                'terms': [{'irrep': '2E3pp', 'mult': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "1E_2''",
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "1E_4''",
                'terms': [{'irrep': '1E4pp', 'mult': 1}]
            },
            {
                'a': 'E9hpp',
                'antisymmetric': [],
                'b': 'E9hpp',
                'diagonal': True,
                'display': "A''",
                'symmetric': [{'irrep': 'App', 'mult': 1}],
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': 'E9hpp',
                'b': 'E11hpp',
                'diagonal': False,
                'display': "1E_1''",
                'terms': [{'irrep': '1E1pp', 'mult': 1}]
            },
            {
                'a': 'E9hpp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "2E_2''",
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': 'E9hpp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "1E_3''",
                'terms': [{'irrep': '1E3pp', 'mult': 1}]
            },
            {
                'a': 'E9hpp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "2E_4''",
                'terms': [{'irrep': '2E4pp', 'mult': 1}]
            },
            {
                'a': 'E11hpp',
                'antisymmetric': [],
                'b': 'E11hpp',
                'diagonal': True,
                'display': "1E_2''",
                'symmetric': [{'irrep': '1E2pp', 'mult': 1}],
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': 'E11hpp',
                'b': 'E13hpp',
                'diagonal': False,
                'display': "2E_1''",
                'terms': [{'irrep': '2E1pp', 'mult': 1}]
            },
            {
                'a': 'E11hpp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "1E_4''",
                'terms': [{'irrep': '1E4pp', 'mult': 1}]
            },
            {
                'a': 'E11hpp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "2E_3''",
                'terms': [{'irrep': '2E3pp', 'mult': 1}]
            },
            {
                'a': 'E13hpp',
                'antisymmetric': [],
                'b': 'E13hpp',
                'diagonal': True,
                'display': "2E_4''",
                'symmetric': [{'irrep': '2E4pp', 'mult': 1}],
                'terms': [{'irrep': '2E4pp', 'mult': 1}]
            },
            {
                'a': 'E13hpp',
                'b': 'E15hpp',
                'diagonal': False,
                'display': "1E_1''",
                'terms': [{'irrep': '1E1pp', 'mult': 1}]
            },
            {
                'a': 'E13hpp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "1E_3''",
                'terms': [{'irrep': '1E3pp', 'mult': 1}]
            },
            {
                'a': 'E15hpp',
                'antisymmetric': [],
                'b': 'E15hpp',
                'diagonal': True,
                'display': "2E_3''",
                'symmetric': [{'irrep': '2E3pp', 'mult': 1}],
                'terms': [{'irrep': '2E3pp', 'mult': 1}]
            },
            {
                'a': 'E15hpp',
                'b': 'E17hpp',
                'diagonal': False,
                'display': "2E_1''",
                'terms': [{'irrep': '2E1pp', 'mult': 1}]
            },
            {
                'a': 'E17hpp',
                'antisymmetric': [],
                'b': 'E17hpp',
                'diagonal': True,
                'display': "1E_1''",
                'symmetric': [{'irrep': '1E1pp', 'mult': 1}],
                'terms': [{'irrep': '1E1pp', 'mult': 1}]
            }
        ],
        'vector_products': 'rotation/C9h#/fusion/products'
    },
    'group': {
        'abstract_type': 'Z_36',
        'alternative_names': [],
        'altmann_T': 67,
        'automorphisms': {
            'class_orbits': [
                ['E'],
                ['bE'],
                ['C9', 'bC92', 'bC94', 'bC95', 'bC97', 'C98'],
                ['bC9', 'C92', 'C94', 'C95', 'C97', 'bC98'],
                ['C3', 'C32'],
                ['bC3', 'bC32'],
                ['sh', 'bsh'],
                ['S9', 'bS9', 'S911', 'bS911', 'S913', 'bS913', 'S95', 'bS95', 'S97', 'bS97', 'S917', 'bS917'],
                ['S3', 'bS3', 'S35', 'bS35']
            ],
            'induced_class_orbits': [
                ['E'],
                ['bE'],
                ['C9', 'C98'],
                ['bC9', 'bC98'],
                ['C92', 'C97'],
                ['bC92', 'bC97'],
                ['C3', 'C32'],
                ['bC3', 'bC32'],
                ['C94', 'C95'],
                ['bC94', 'bC95'],
                ['sh', 'bsh'],
                ['S9', 'S917'],
                ['bS9', 'bS917'],
                ['S911', 'S97'],
                ['bS911', 'bS97'],
                ['S3', 'S35'],
                ['bS3', 'bS35'],
                ['S913', 'S95'],
                ['bS913', 'bS95']
            ],
            'induced_irrep_orbits': [
                ['Ap'],
                ['1E1p', '2E1p'],
                ['1E2p', '2E2p'],
                ['1E3p', '2E3p'],
                ['1E4p', '2E4p'],
                ['App'],
                ['1E1pp', '2E1pp'],
                ['1E2pp', '2E2pp'],
                ['1E3pp', '2E3pp'],
                ['1E4pp', '2E4pp'],
                ['E1hp', 'E1hpp'],
                ['E3hp', 'E3hpp'],
                ['E5hp', 'E5hpp'],
                ['E7hp', 'E7hpp'],
                ['E9hp', 'E9hpp'],
                ['E11hp', 'E11hpp'],
                ['E13hp', 'E13hpp'],
                ['E15hp', 'E15hpp'],
                ['E17hp', 'E17hpp']
            ],
            'induced_order': 2,
            'inner_order': 1,
            'irrep_orbits': [
                ['Ap'],
                ['1E1p', '2E1p', '1E2p', '2E2p', '1E4p', '2E4p'],
                ['1E3p', '2E3p'],
                ['App'],
                ['1E1pp', '2E1pp', '1E2pp', '2E2pp', '1E4pp', '2E4pp'],
                ['1E3pp', '2E3pp'],
                [
                    'E1hp',
                    'E5hp',
                    'E7hp',
                    'E11hp',
                    'E13hp',
                    'E17hp',
                    'E1hpp',
                    'E5hpp',
                    'E7hpp',
                    'E11hpp',
                    'E13hpp',
                    'E17hpp'
                ],
                ['E3hp', 'E15hp', 'E3hpp', 'E15hpp'],
                ['E9hp', 'E9hpp']
            ],
            'order': 12,
            'outer_order': 12
        },
        'center': {'double_class': '2C9h', 'index': 1, 'node': 'n08', 'order': 36, 'symbol': '2C_9h'},
        'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
        'commutator_subgroup': {'double_class': 'C1', 'index': 36, 'node': 'n00', 'order': 1, 'symbol': 'C_1'},
        'conway_smith': {'reason': 'not-in-source', 'value': None},
        'cover_of': 'rotation/C9h#',
        'gap_smallgroup_id': [36, 2],
        'hermann_mauguin': '^d-18',
        'hk': {'H': '2C_18', 'K': '2C_9'},
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
        'order': 36,
        'product_form': {
            'count': {'direct': 1, 'semidirect': 0},
            'decomposable': True,
            'direct': [
                {
                    'H': {
                        'class_ids': ['C92', 'C94', 'C95', 'C97', 'E', 'bC3', 'bC32', 'bC9', 'bC98'],
                        'class_size': 1,
                        'double_class': 'C9',
                        'node': 'n05',
                        'order': 9,
                        'symbol': 'C_9'
                    },
                    'K': {
                        'class_ids': ['E', 'bE', 'bsh', 'sh'],
                        'class_size': 1,
                        'double_class': '2C1v',
                        'node': 'n03',
                        'order': 4,
                        'symbol': '2C_s'
                    },
                    'symbol': 'C_9 x 2C_s'
                }
            ],
            'semidirect': [],
            'su2_subgroup': {
                'double_class': '2C9',
                'improper_complements': [],
                'index': 2,
                'node': 'n07',
                'symbol': '2C_9'
            }
        },
        'schur_multiplier': {'invariants': [], 'order': 1},
        'su2_subgroup': '2C_9',
        'symbol': '2C_9h',
        'symmetry_number': 'rotation/C9h#/group/symmetry_number'
    },
    'harmonics': 'rotation/C9h#/fundamental_domain/harmonics',
    'invariants': {
        'binary': {
            'generators': [
                {'degree': 2, 'poly': {'1': Rational(1,1)}},
                {'degree': 36, 'poly': {'0': Rational(1,1)}},
                {'degree': 36, 'poly': {'36': Rational(1,1)}}
            ],
            'hilbert_series': {
                'denominator': [2, 36],
                'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
            },
            'image_order': 36,
            'relation': {
                'degree': 72,
                'terms': [
                    {'exponents': [0, 1, 1], 'value': Rational(-1,1)},
                    {'exponents': [36, 0, 0], 'value': Rational(1,1)}
                ]
            },
            'semi_invariants': [
                {
                    'generators': [
                        {'degree': 16, 'poly': {'0': Rational(1,1)}},
                        {'degree': 20, 'poly': {'20': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1]
                    },
                    'irrep': "1E_1'",
                    'irrep_id': '1E1p'
                },
                {
                    'generators': [
                        {'degree': 16, 'poly': {'16': Rational(1,1)}},
                        {'degree': 20, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1]
                    },
                    'irrep': "2E_1'",
                    'irrep_id': '2E1p'
                },
                {
                    'generators': [
                        {'degree': 4, 'poly': {'4': Rational(1,1)}},
                        {'degree': 32, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "1E_2'",
                    'irrep_id': '1E2p'
                },
                {
                    'generators': [
                        {'degree': 4, 'poly': {'0': Rational(1,1)}},
                        {'degree': 32, 'poly': {'32': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "2E_2'",
                    'irrep_id': '2E2p'
                },
                {
                    'generators': [
                        {'degree': 12, 'poly': {'0': Rational(1,1)}},
                        {'degree': 24, 'poly': {'24': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "1E_3'",
                    'irrep_id': '1E3p'
                },
                {
                    'generators': [
                        {'degree': 12, 'poly': {'12': Rational(1,1)}},
                        {'degree': 24, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "2E_3'",
                    'irrep_id': '2E3p'
                },
                {
                    'generators': [
                        {'degree': 8, 'poly': {'8': Rational(1,1)}},
                        {'degree': 28, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "1E_4'",
                    'irrep_id': '1E4p'
                },
                {
                    'generators': [
                        {'degree': 8, 'poly': {'0': Rational(1,1)}},
                        {'degree': 28, 'poly': {'28': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "2E_4'",
                    'irrep_id': '2E4p'
                },
                {
                    'generators': [
                        {'degree': 18, 'poly': {'0': Rational(1,1)}},
                        {'degree': 18, 'poly': {'18': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]
                    },
                    'irrep': "A''",
                    'irrep_id': 'App'
                },
                {
                    'generators': [
                        {'degree': 2, 'poly': {'2': Rational(1,1)}},
                        {'degree': 34, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "1E_1''",
                    'irrep_id': '1E1pp'
                },
                {
                    'generators': [
                        {'degree': 2, 'poly': {'0': Rational(1,1)}},
                        {'degree': 34, 'poly': {'34': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "2E_1''",
                    'irrep_id': '2E1pp'
                },
                {
                    'generators': [
                        {'degree': 14, 'poly': {'0': Rational(1,1)}},
                        {'degree': 22, 'poly': {'22': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "1E_2''",
                    'irrep_id': '1E2pp'
                },
                {
                    'generators': [
                        {'degree': 14, 'poly': {'14': Rational(1,1)}},
                        {'degree': 22, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "2E_2''",
                    'irrep_id': '2E2pp'
                },
                {
                    'generators': [
                        {'degree': 6, 'poly': {'6': Rational(1,1)}},
                        {'degree': 30, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "1E_3''",
                    'irrep_id': '1E3pp'
                },
                {
                    'generators': [
                        {'degree': 6, 'poly': {'0': Rational(1,1)}},
                        {'degree': 30, 'poly': {'30': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "2E_3''",
                    'irrep_id': '2E3pp'
                },
                {
                    'generators': [
                        {'degree': 10, 'poly': {'0': Rational(1,1)}},
                        {'degree': 26, 'poly': {'26': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "1E_4''",
                    'irrep_id': '1E4pp'
                },
                {
                    'generators': [
                        {'degree': 10, 'poly': {'10': Rational(1,1)}},
                        {'degree': 26, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "2E_4''",
                    'irrep_id': '2E4pp'
                },
                {
                    'generators': [
                        {'degree': 1, 'poly': {'1': Rational(1,1)}},
                        {'degree': 35, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp'
                },
                {
                    'generators': [
                        {'degree': 3, 'poly': {'0': Rational(1,1)}},
                        {'degree': 33, 'poly': {'33': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp'
                },
                {
                    'generators': [
                        {'degree': 5, 'poly': {'5': Rational(1,1)}},
                        {'degree': 31, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp'
                },
                {
                    'generators': [
                        {'degree': 7, 'poly': {'0': Rational(1,1)}},
                        {'degree': 29, 'poly': {'29': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp'
                },
                {
                    'generators': [
                        {'degree': 9, 'poly': {'9': Rational(1,1)}},
                        {'degree': 27, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp'
                },
                {
                    'generators': [
                        {'degree': 11, 'poly': {'0': Rational(1,1)}},
                        {'degree': 25, 'poly': {'25': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_11/2'",
                    'irrep_id': 'E11hp'
                },
                {
                    'generators': [
                        {'degree': 13, 'poly': {'13': Rational(1,1)}},
                        {'degree': 23, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_13/2'",
                    'irrep_id': 'E13hp'
                },
                {
                    'generators': [
                        {'degree': 15, 'poly': {'0': Rational(1,1)}},
                        {'degree': 21, 'poly': {'21': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_15/2'",
                    'irrep_id': 'E15hp'
                },
                {
                    'generators': [
                        {'degree': 17, 'poly': {'17': Rational(1,1)}},
                        {'degree': 19, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]
                    },
                    'irrep': "E_17/2'",
                    'irrep_id': 'E17hp'
                },
                {
                    'generators': [
                        {'degree': 1, 'poly': {'0': Rational(1,1)}},
                        {'degree': 35, 'poly': {'35': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp'
                },
                {
                    'generators': [
                        {'degree': 3, 'poly': {'3': Rational(1,1)}},
                        {'degree': 33, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp'
                },
                {
                    'generators': [
                        {'degree': 5, 'poly': {'0': Rational(1,1)}},
                        {'degree': 31, 'poly': {'31': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp'
                },
                {
                    'generators': [
                        {'degree': 7, 'poly': {'7': Rational(1,1)}},
                        {'degree': 29, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp'
                },
                {
                    'generators': [
                        {'degree': 9, 'poly': {'0': Rational(1,1)}},
                        {'degree': 27, 'poly': {'27': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp'
                },
                {
                    'generators': [
                        {'degree': 11, 'poly': {'11': Rational(1,1)}},
                        {'degree': 25, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_11/2''",
                    'irrep_id': 'E11hpp'
                },
                {
                    'generators': [
                        {'degree': 13, 'poly': {'0': Rational(1,1)}},
                        {'degree': 23, 'poly': {'23': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_13/2''",
                    'irrep_id': 'E13hpp'
                },
                {
                    'generators': [
                        {'degree': 15, 'poly': {'15': Rational(1,1)}},
                        {'degree': 21, 'poly': {'0': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': "E_15/2''",
                    'irrep_id': 'E15hpp'
                },
                {
                    'generators': [
                        {'degree': 17, 'poly': {'0': Rational(1,1)}},
                        {'degree': 19, 'poly': {'19': Rational(1,1)}}
                    ],
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]
                    },
                    'irrep': "E_17/2''",
                    'irrep_id': 'E17hpp'
                }
            ],
            'type': 'A_35'
        },
        'molien': {
            'irreps': [
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [36], 'numerator': [1]},
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [12], 'numerator': [1]},
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [36], 'numerator': [1]},
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [36], 'numerator': [1]},
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [4], 'numerator': [1]},
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [36], 'numerator': [1]},
                    'irrep': "E_11/2'",
                    'irrep_id': 'E11hp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [36], 'numerator': [1]},
                    'irrep': "E_13/2'",
                    'irrep_id': 'E13hp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [12], 'numerator': [1]},
                    'irrep': "E_15/2'",
                    'irrep_id': 'E15hp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [36], 'numerator': [1]},
                    'irrep': "E_17/2'",
                    'irrep_id': 'E17hp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [36], 'numerator': [1]},
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [12], 'numerator': [1]},
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [36], 'numerator': [1]},
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [36], 'numerator': [1]},
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [4], 'numerator': [1]},
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [36], 'numerator': [1]},
                    'irrep': "E_11/2''",
                    'irrep_id': 'E11hpp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [36], 'numerator': [1]},
                    'irrep': "E_13/2''",
                    'irrep_id': 'E13hpp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [12], 'numerator': [1]},
                    'irrep': "E_15/2''",
                    'irrep_id': 'E15hpp'
                },
                {
                    'dim': 1,
                    'hilbert_series': {'denominator': [36], 'numerator': [1]},
                    'irrep': "E_17/2''",
                    'irrep_id': 'E17hpp'
                }
            ],
            'levels': [
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'kind': 'complex pair',
                    'members': ['E1hp', 'E1hpp']
                },
                {
                    'dim': 2,
                    'hilbert_series': {'denominator': [2, 12], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'kind': 'complex pair',
                    'members': ['E3hp', 'E3hpp']
                },
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'kind': 'complex pair',
                    'members': ['E5hp', 'E5hpp']
                },
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'kind': 'complex pair',
                    'members': ['E7hp', 'E7hpp']
                },
                {
                    'dim': 2,
                    'hilbert_series': {'denominator': [2, 4], 'numerator': [1, 0, 0, 0, 1]},
                    'kind': 'complex pair',
                    'members': ['E9hp', 'E9hpp']
                },
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'kind': 'complex pair',
                    'members': ['E11hp', 'E11hpp']
                },
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'kind': 'complex pair',
                    'members': ['E13hp', 'E13hpp']
                },
                {
                    'dim': 2,
                    'hilbert_series': {'denominator': [2, 12], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'kind': 'complex pair',
                    'members': ['E15hp', 'E15hpp']
                },
                {
                    'dim': 2,
                    'hilbert_series': {
                        'denominator': [2, 36],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'kind': 'complex pair',
                    'members': ['E17hp', 'E17hpp']
                }
            ]
        },
        'vector_pairs': 'rotation/C9h#/invariants/vector_pairs'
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
            },
            {
                'dim': 2,
                'kind': 'complex pair',
                'members': ['E11hp', 'E11hpp'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                    {
                        'n': 1,
                        'terms': [{'irrep': 'E11hp', 'multiplicity': 1}, {'irrep': 'E11hpp', 'multiplicity': 1}]
                    },
                    {'n': 2, 'terms': [{'irrep': 'Ap', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'complex pair',
                'members': ['E13hp', 'E13hpp'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                    {
                        'n': 1,
                        'terms': [{'irrep': 'E13hp', 'multiplicity': 1}, {'irrep': 'E13hpp', 'multiplicity': 1}]
                    },
                    {'n': 2, 'terms': [{'irrep': 'Ap', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'complex pair',
                'members': ['E15hp', 'E15hpp'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                    {
                        'n': 1,
                        'terms': [{'irrep': 'E15hp', 'multiplicity': 1}, {'irrep': 'E15hpp', 'multiplicity': 1}]
                    },
                    {'n': 2, 'terms': [{'irrep': 'Ap', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'complex pair',
                'members': ['E17hp', 'E17hpp'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                    {
                        'n': 1,
                        'terms': [{'irrep': 'E17hp', 'multiplicity': 1}, {'irrep': 'E17hpp', 'multiplicity': 1}]
                    },
                    {'n': 2, 'terms': [{'irrep': 'Ap', 'multiplicity': 1}]}
                ]
            }
        ],
        'rule': 'Lambda^n of the spinor level L, n = 0, ..., dim L: chi = e_n(g), n e_n = sum_{k=1}^{n} (-1)^(k-1) e_(n-k) chi_L(g^k); Lambda^(d-n)(L) = Lambda^n(L) (x) Lambda^d(L)'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2C9h.json.gz',
        'levels': [
            {
                'dimension': 1,
                'level': 'E1hp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E3hp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E5hp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E7hp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E9hp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E11hp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E13hp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E15hp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E17hp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E1hpp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E3hpp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E5hpp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E7hpp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E9hpp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E11hpp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E13hpp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E15hpp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'E17hpp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                'rows': {'axial': {'count': [0, 4, 0, 4, 0]}, 'polar': {'count': [2, 0, 4, 0, 4]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 4, 0, 0, 0, 0, 0, 0, 2, 0, 2]},
                    'polar': {'denominator': [2, 9], 'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 0, 4]}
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
                        {'irrep': '1E3pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 0,
                    'g_matrix_rank': 3,
                    'operator_span': 10,
                    'splits_first_order': {'axial': [1], 'polar': [0, 2]}
                },
                'rows': {'axial': {'count': [0, 10, 0, 16, 0]}, 'polar': {'count': [4, 0, 14, 0, 16]}},
                'series': {
                    'axial': {'denominator': [2, 9], 'numerator': [0, 10, 0, 6, 0, 0, 2, 0, 10, 0, 4]},
                    'polar': {'denominator': [2, 9], 'numerator': [4, 0, 10, 0, 2, 0, 0, 6, 0, 10]}
                }
            }
        ]
    },
    'orbifold': 'rotation/C9h#/orbifold',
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
                    {'irrep': "1E_3''", 'irrep_id': '1E3pp', 'multiplicity': 1},
                    {'irrep': "2E_3''", 'irrep_id': '2E3pp', 'multiplicity': 1}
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
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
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
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "1E_1'",
                'orbital_id': '1E1p',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "1E_3'", 'irrep_id': '1E3p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "1E_1'",
                'orbital_id': '1E1p',
                'terms': [
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "1E_1'",
                'orbital_id': '1E1p',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "1E_3'", 'irrep_id': '1E3p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1},
                    {'irrep': "1E_4''", 'irrep_id': '1E4pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "1E_1'",
                'orbital_id': '1E1p',
                'terms': [
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "2E_1'",
                'orbital_id': '2E1p',
                'terms': [
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1}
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
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "2E_1'",
                'orbital_id': '2E1p',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "2E_3'", 'irrep_id': '2E3p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "2E_1'",
                'orbital_id': '2E1p',
                'terms': [
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "2E_1'",
                'orbital_id': '2E1p',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "2E_3'", 'irrep_id': '2E3p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1},
                    {'irrep': "2E_4''", 'irrep_id': '2E4pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "2E_1'",
                'orbital_id': '2E1p',
                'terms': [
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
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
                    {'irrep': "1E_3''", 'irrep_id': '1E3pp', 'multiplicity': 1}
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
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "1E_4'", 'irrep_id': '1E4p', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "1E_3''", 'irrep_id': '1E3pp', 'multiplicity': 1}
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
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "1E_4'", 'irrep_id': '1E4p', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "1E_3''", 'irrep_id': '1E3pp', 'multiplicity': 1},
                    {'irrep': "2E_4''", 'irrep_id': '2E4pp', 'multiplicity': 1}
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
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1}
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
                    {'irrep': "2E_3''", 'irrep_id': '2E3pp', 'multiplicity': 1}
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
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "2E_4'", 'irrep_id': '2E4p', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "2E_3''", 'irrep_id': '2E3pp', 'multiplicity': 1}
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
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "2E_4'", 'irrep_id': '2E4p', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "2E_3''", 'irrep_id': '2E3pp', 'multiplicity': 1},
                    {'irrep': "1E_4''", 'irrep_id': '1E4pp', 'multiplicity': 1}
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
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "1E_3'",
                'orbital_id': '1E3p',
                'terms': [
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "1E_3'",
                'orbital_id': '1E3p',
                'terms': [
                    {'irrep': "1E_3'", 'irrep_id': '1E3p', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1},
                    {'irrep': "1E_4''", 'irrep_id': '1E4pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "1E_3'",
                'orbital_id': '1E3p',
                'terms': [
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "1E_3'",
                'orbital_id': '1E3p',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "1E_3'", 'irrep_id': '1E3p', 'multiplicity': 1},
                    {'irrep': "2E_4'", 'irrep_id': '2E4p', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1},
                    {'irrep': "1E_4''", 'irrep_id': '1E4pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "1E_3'",
                'orbital_id': '1E3p',
                'terms': [
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "1E_3'",
                'orbital_id': '1E3p',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "1E_3'", 'irrep_id': '1E3p', 'multiplicity': 1},
                    {'irrep': "2E_4'", 'irrep_id': '2E4p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1},
                    {'irrep': "2E_3''", 'irrep_id': '2E3pp', 'multiplicity': 1},
                    {'irrep': "1E_4''", 'irrep_id': '1E4pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "1E_3'",
                'orbital_id': '1E3p',
                'terms': [
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "2E_3'",
                'orbital_id': '2E3p',
                'terms': [
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "2E_3'",
                'orbital_id': '2E3p',
                'terms': [
                    {'irrep': "2E_3'", 'irrep_id': '2E3p', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1},
                    {'irrep': "2E_4''", 'irrep_id': '2E4pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "2E_3'",
                'orbital_id': '2E3p',
                'terms': [
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "2E_3'",
                'orbital_id': '2E3p',
                'terms': [
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "2E_3'", 'irrep_id': '2E3p', 'multiplicity': 1},
                    {'irrep': "1E_4'", 'irrep_id': '1E4p', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1},
                    {'irrep': "2E_4''", 'irrep_id': '2E4pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "2E_3'",
                'orbital_id': '2E3p',
                'terms': [
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "2E_3'",
                'orbital_id': '2E3p',
                'terms': [
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "2E_3'", 'irrep_id': '2E3p', 'multiplicity': 1},
                    {'irrep': "1E_4'", 'irrep_id': '1E4p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1},
                    {'irrep': "1E_3''", 'irrep_id': '1E3pp', 'multiplicity': 1},
                    {'irrep': "2E_4''", 'irrep_id': '2E4pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "2E_3'",
                'orbital_id': '2E3p',
                'terms': [
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "1E_4'",
                'orbital_id': '1E4p',
                'terms': [
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "1E_4'",
                'orbital_id': '1E4p',
                'terms': [
                    {'irrep': "1E_4'", 'irrep_id': '1E4p', 'multiplicity': 1},
                    {'irrep': "1E_3''", 'irrep_id': '1E3pp', 'multiplicity': 1},
                    {'irrep': "2E_4''", 'irrep_id': '2E4pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "1E_4'",
                'orbital_id': '1E4p',
                'terms': [
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "1E_4'",
                'orbital_id': '1E4p',
                'terms': [
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "2E_3'", 'irrep_id': '2E3p', 'multiplicity': 1},
                    {'irrep': "1E_4'", 'irrep_id': '1E4p', 'multiplicity': 1},
                    {'irrep': "1E_3''", 'irrep_id': '1E3pp', 'multiplicity': 1},
                    {'irrep': "2E_4''", 'irrep_id': '2E4pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "1E_4'",
                'orbital_id': '1E4p',
                'terms': [
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "1E_4'",
                'orbital_id': '1E4p',
                'terms': [
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "2E_3'", 'irrep_id': '2E3p', 'multiplicity': 1},
                    {'irrep': "1E_4'", 'irrep_id': '1E4p', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1},
                    {'irrep': "1E_3''", 'irrep_id': '1E3pp', 'multiplicity': 1},
                    {'irrep': "2E_4''", 'irrep_id': '2E4pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "1E_4'",
                'orbital_id': '1E4p',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "2E_4'",
                'orbital_id': '2E4p',
                'terms': [
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "2E_4'",
                'orbital_id': '2E4p',
                'terms': [
                    {'irrep': "2E_4'", 'irrep_id': '2E4p', 'multiplicity': 1},
                    {'irrep': "2E_3''", 'irrep_id': '2E3pp', 'multiplicity': 1},
                    {'irrep': "1E_4''", 'irrep_id': '1E4pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "2E_4'",
                'orbital_id': '2E4p',
                'terms': [
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "2E_4'",
                'orbital_id': '2E4p',
                'terms': [
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "1E_3'", 'irrep_id': '1E3p', 'multiplicity': 1},
                    {'irrep': "2E_4'", 'irrep_id': '2E4p', 'multiplicity': 1},
                    {'irrep': "2E_3''", 'irrep_id': '2E3pp', 'multiplicity': 1},
                    {'irrep': "1E_4''", 'irrep_id': '1E4pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "2E_4'",
                'orbital_id': '2E4p',
                'terms': [
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "2E_4'",
                'orbital_id': '2E4p',
                'terms': [
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "1E_3'", 'irrep_id': '1E3p', 'multiplicity': 1},
                    {'irrep': "2E_4'", 'irrep_id': '2E4p', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1},
                    {'irrep': "2E_3''", 'irrep_id': '2E3pp', 'multiplicity': 1},
                    {'irrep': "1E_4''", 'irrep_id': '1E4pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "2E_4'",
                'orbital_id': '2E4p',
                'terms': [
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "A''",
                'orbital_id': 'App',
                'terms': [
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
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
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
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
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "A''",
                'orbital_id': 'App',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "1E_3'", 'irrep_id': '1E3p', 'multiplicity': 1},
                    {'irrep': "2E_3'", 'irrep_id': '2E3p', 'multiplicity': 1},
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
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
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
                    {'irrep': "1E_3''", 'irrep_id': '1E3pp', 'multiplicity': 1}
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
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "1E_4'", 'irrep_id': '1E4p', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "1E_3''", 'irrep_id': '1E3pp', 'multiplicity': 1}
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
                    {'irrep': "2E_3''", 'irrep_id': '2E3pp', 'multiplicity': 1}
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
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "2E_4'", 'irrep_id': '2E4p', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "2E_3''", 'irrep_id': '2E3pp', 'multiplicity': 1}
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
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "1E_2''",
                'orbital_id': '1E2pp',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "1E_3'", 'irrep_id': '1E3p', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "1E_2''",
                'orbital_id': '1E2pp',
                'terms': [
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "1E_2''",
                'orbital_id': '1E2pp',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "1E_3'", 'irrep_id': '1E3p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1},
                    {'irrep': "1E_4''", 'irrep_id': '1E4pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "1E_2''",
                'orbital_id': '1E2pp',
                'terms': [
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "1E_2''",
                'orbital_id': '1E2pp',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "1E_3'", 'irrep_id': '1E3p', 'multiplicity': 1},
                    {'irrep': "2E_4'", 'irrep_id': '2E4p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1},
                    {'irrep': "1E_4''", 'irrep_id': '1E4pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "1E_2''",
                'orbital_id': '1E2pp',
                'terms': [
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "2E_2''",
                'orbital_id': '2E2pp',
                'terms': [
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "2E_2''",
                'orbital_id': '2E2pp',
                'terms': [
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "2E_3'", 'irrep_id': '2E3p', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "2E_2''",
                'orbital_id': '2E2pp',
                'terms': [
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "2E_2''",
                'orbital_id': '2E2pp',
                'terms': [
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "2E_3'", 'irrep_id': '2E3p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1},
                    {'irrep': "2E_4''", 'irrep_id': '2E4pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "2E_2''",
                'orbital_id': '2E2pp',
                'terms': [
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "2E_2''",
                'orbital_id': '2E2pp',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "2E_3'", 'irrep_id': '2E3p', 'multiplicity': 1},
                    {'irrep': "1E_4'", 'irrep_id': '1E4p', 'multiplicity': 1},
                    {'irrep': "A''", 'irrep_id': 'App', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1},
                    {'irrep': "2E_4''", 'irrep_id': '2E4pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "2E_2''",
                'orbital_id': '2E2pp',
                'terms': [
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "1E_3''",
                'orbital_id': '1E3pp',
                'terms': [
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "1E_3''",
                'orbital_id': '1E3pp',
                'terms': [
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "1E_4'", 'irrep_id': '1E4p', 'multiplicity': 1},
                    {'irrep': "1E_3''", 'irrep_id': '1E3pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "1E_3''",
                'orbital_id': '1E3pp',
                'terms': [
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "1E_3''",
                'orbital_id': '1E3pp',
                'terms': [
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "1E_4'", 'irrep_id': '1E4p', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "1E_3''", 'irrep_id': '1E3pp', 'multiplicity': 1},
                    {'irrep': "2E_4''", 'irrep_id': '2E4pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "1E_3''",
                'orbital_id': '1E3pp',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "1E_3''",
                'orbital_id': '1E3pp',
                'terms': [
                    {'irrep': "A'", 'irrep_id': 'Ap', 'multiplicity': 1},
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "2E_3'", 'irrep_id': '2E3p', 'multiplicity': 1},
                    {'irrep': "1E_4'", 'irrep_id': '1E4p', 'multiplicity': 1},
                    {'irrep': "1E_1''", 'irrep_id': '1E1pp', 'multiplicity': 1},
                    {'irrep': "1E_3''", 'irrep_id': '1E3pp', 'multiplicity': 1},
                    {'irrep': "2E_4''", 'irrep_id': '2E4pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "1E_3''",
                'orbital_id': '1E3pp',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "2E_3''",
                'orbital_id': '2E3pp',
                'terms': [
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "2E_3''",
                'orbital_id': '2E3pp',
                'terms': [
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "2E_4'", 'irrep_id': '2E4p', 'multiplicity': 1},
                    {'irrep': "2E_3''", 'irrep_id': '2E3pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "2E_3''",
                'orbital_id': '2E3pp',
                'terms': [
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "2E_3''",
                'orbital_id': '2E3pp',
                'terms': [
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "2E_4'", 'irrep_id': '2E4p', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "2E_3''", 'irrep_id': '2E3pp', 'multiplicity': 1},
                    {'irrep': "1E_4''", 'irrep_id': '1E4pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "2E_3''",
                'orbital_id': '2E3pp',
                'terms': [
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "2E_3''",
                'orbital_id': '2E3pp',
                'terms': [
                    {'irrep': "A'", 'irrep_id': 'Ap', 'multiplicity': 1},
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "1E_3'", 'irrep_id': '1E3p', 'multiplicity': 1},
                    {'irrep': "2E_4'", 'irrep_id': '2E4p', 'multiplicity': 1},
                    {'irrep': "2E_1''", 'irrep_id': '2E1pp', 'multiplicity': 1},
                    {'irrep': "2E_3''", 'irrep_id': '2E3pp', 'multiplicity': 1},
                    {'irrep': "1E_4''", 'irrep_id': '1E4pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "2E_3''",
                'orbital_id': '2E3pp',
                'terms': [
                    {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'multiplicity': 1},
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "1E_4''",
                'orbital_id': '1E4pp',
                'terms': [
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "1E_4''",
                'orbital_id': '1E4pp',
                'terms': [
                    {'irrep': "1E_3'", 'irrep_id': '1E3p', 'multiplicity': 1},
                    {'irrep': "2E_4'", 'irrep_id': '2E4p', 'multiplicity': 1},
                    {'irrep': "1E_4''", 'irrep_id': '1E4pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "1E_4''",
                'orbital_id': '1E4pp',
                'terms': [
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "1E_4''",
                'orbital_id': '1E4pp',
                'terms': [
                    {'irrep': "1E_3'", 'irrep_id': '1E3p', 'multiplicity': 1},
                    {'irrep': "2E_4'", 'irrep_id': '2E4p', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1},
                    {'irrep': "2E_3''", 'irrep_id': '2E3pp', 'multiplicity': 1},
                    {'irrep': "1E_4''", 'irrep_id': '1E4pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "1E_4''",
                'orbital_id': '1E4pp',
                'terms': [
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "1E_4''",
                'orbital_id': '1E4pp',
                'terms': [
                    {'irrep': "1E_1'", 'irrep_id': '1E1p', 'multiplicity': 1},
                    {'irrep': "2E_2'", 'irrep_id': '2E2p', 'multiplicity': 1},
                    {'irrep': "1E_3'", 'irrep_id': '1E3p', 'multiplicity': 1},
                    {'irrep': "2E_4'", 'irrep_id': '2E4p', 'multiplicity': 1},
                    {'irrep': "1E_2''", 'irrep_id': '1E2pp', 'multiplicity': 1},
                    {'irrep': "2E_3''", 'irrep_id': '2E3pp', 'multiplicity': 1},
                    {'irrep': "1E_4''", 'irrep_id': '1E4pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "1E_4''",
                'orbital_id': '1E4pp',
                'terms': [
                    {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'multiplicity': 1},
                    {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'multiplicity': 1},
                    {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'multiplicity': 1},
                    {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'multiplicity': 1},
                    {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'multiplicity': 1},
                    {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'multiplicity': 1},
                    {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'multiplicity': 1},
                    {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': "2E_4''",
                'orbital_id': '2E4pp',
                'terms': [
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': "2E_4''",
                'orbital_id': '2E4pp',
                'terms': [
                    {'irrep': "2E_3'", 'irrep_id': '2E3p', 'multiplicity': 1},
                    {'irrep': "1E_4'", 'irrep_id': '1E4p', 'multiplicity': 1},
                    {'irrep': "2E_4''", 'irrep_id': '2E4pp', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': "2E_4''",
                'orbital_id': '2E4pp',
                'terms': [
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': "2E_4''",
                'orbital_id': '2E4pp',
                'terms': [
                    {'irrep': "2E_3'", 'irrep_id': '2E3p', 'multiplicity': 1},
                    {'irrep': "1E_4'", 'irrep_id': '1E4p', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1},
                    {'irrep': "1E_3''", 'irrep_id': '1E3pp', 'multiplicity': 1},
                    {'irrep': "2E_4''", 'irrep_id': '2E4pp', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': "2E_4''",
                'orbital_id': '2E4pp',
                'terms': [
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': "2E_4''",
                'orbital_id': '2E4pp',
                'terms': [
                    {'irrep': "2E_1'", 'irrep_id': '2E1p', 'multiplicity': 1},
                    {'irrep': "1E_2'", 'irrep_id': '1E2p', 'multiplicity': 1},
                    {'irrep': "2E_3'", 'irrep_id': '2E3p', 'multiplicity': 1},
                    {'irrep': "1E_4'", 'irrep_id': '1E4p', 'multiplicity': 1},
                    {'irrep': "2E_2''", 'irrep_id': '2E2pp', 'multiplicity': 1},
                    {'irrep': "1E_3''", 'irrep_id': '1E3pp', 'multiplicity': 1},
                    {'irrep': "2E_4''", 'irrep_id': '2E4pp', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': "2E_4''",
                'orbital_id': '2E4pp',
                'terms': [
                    {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'multiplicity': 1},
                    {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'multiplicity': 1},
                    {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'multiplicity': 1},
                    {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'multiplicity': 1},
                    {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'multiplicity': 1},
                    {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'multiplicity': 1},
                    {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'multiplicity': 1},
                    {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'multiplicity': 1}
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
                                'irrep': "E_15/2'",
                                'irrep_id': 'E15hp',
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
                                'irrep': "E_17/2''",
                                'irrep_id': 'E17hpp',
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
                                'irrep': "E_17/2'",
                                'irrep_id': 'E17hp',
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
                                'irrep': "E_15/2''",
                                'irrep_id': 'E15hpp',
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
                                'irrep': "E_17/2'",
                                'irrep_id': 'E17hp',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'c': Rational(1,1), 'function': 'p_z', 'twoMs': -1}], 'mu': 1}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': "E_17/2''",
                                'irrep_id': 'E17hpp',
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
                                'irrep': "E_15/2'",
                                'irrep_id': 'E15hp',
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
                                'irrep': "E_17/2''",
                                'irrep_id': 'E17hpp',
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
                                'irrep': "E_17/2'",
                                'irrep_id': 'E17hp',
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
                                'irrep': "E_15/2''",
                                'irrep_id': 'E15hpp',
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
                                'irrep': "E_11/2'",
                                'irrep_id': 'E11hp',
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
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': "E_13/2''",
                                'irrep_id': 'E13hpp',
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
                        'orbital': "1E_3'",
                        'orbital_id': '1E3p'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 1,
                                'irrep': "E_13/2'",
                                'irrep_id': 'E13hp',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'c': Rational(-1,1), 'function': 'f_x(x2-3y2)', 'twoMs': 1},
                                            {
                                                'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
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
                                'irrep': "E_11/2''",
                                'irrep_id': 'E11hpp',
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
                        'orbital': "2E_3'",
                        'orbital_id': '2E3p'
                    },
                    {
                        'blocks': [
                            {
                                'dim': 1,
                                'irrep': "E_17/2'",
                                'irrep_id': 'E17hp',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'c': Rational(1,1), 'function': 'f_z3', 'twoMs': -1}], 'mu': 1}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': "E_17/2''",
                                'irrep_id': 'E17hpp',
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
                                'irrep': "E_15/2'",
                                'irrep_id': 'E15hp',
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
                                'irrep': "E_13/2''",
                                'irrep_id': 'E13hpp',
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
                                'irrep': "E_13/2'",
                                'irrep_id': 'E13hp',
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
                                'irrep': "E_15/2''",
                                'irrep_id': 'E15hpp',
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
            'modulus': 27,
            'residues': [
                {'irrep': "E_1/2'", 'irrep_id': 'E1hp', 'residues': [1]},
                {'irrep': "E_3/2'", 'irrep_id': 'E3hp', 'residues': [24]},
                {'irrep': "E_5/2'", 'irrep_id': 'E5hp', 'residues': [5]},
                {'irrep': "E_7/2'", 'irrep_id': 'E7hp', 'residues': [20]},
                {'irrep': "E_9/2'", 'irrep_id': 'E9hp', 'residues': [9]},
                {'irrep': "E_11/2'", 'irrep_id': 'E11hp', 'residues': [16, 25]},
                {'irrep': "E_13/2'", 'irrep_id': 'E13hp', 'residues': [4, 13]},
                {'irrep': "E_15/2'", 'irrep_id': 'E15hp', 'residues': [12, 21]},
                {'irrep': "E_17/2'", 'irrep_id': 'E17hp', 'residues': [8, 17]},
                {'irrep': "E_1/2''", 'irrep_id': 'E1hpp', 'residues': [26]},
                {'irrep': "E_3/2''", 'irrep_id': 'E3hpp', 'residues': [3]},
                {'irrep': "E_5/2''", 'irrep_id': 'E5hpp', 'residues': [22]},
                {'irrep': "E_7/2''", 'irrep_id': 'E7hpp', 'residues': [7]},
                {'irrep': "E_9/2''", 'irrep_id': 'E9hpp', 'residues': [18]},
                {'irrep': "E_11/2''", 'irrep_id': 'E11hpp', 'residues': [2, 11]},
                {'irrep': "E_13/2''", 'irrep_id': 'E13hpp', 'residues': [14, 23]},
                {'irrep': "E_15/2''", 'irrep_id': 'E15hpp', 'residues': [6, 15]},
                {'irrep': "E_17/2''", 'irrep_id': 'E17hpp', 'residues': [10, 19]}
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
                    'formula': 'floor(2J/36) + floor((2J+1)/36) + 1',
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp'
                },
                {
                    'formula': 'floor((2J+3)/36) + floor((2J+33)/36)',
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp'
                },
                {
                    'formula': 'floor((2J+5)/36) + floor((2J+31)/36)',
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp'
                },
                {
                    'formula': 'floor((2J+7)/36) + floor((2J+29)/36)',
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp'
                },
                {'formula': 'floor((2J+9)/18)', 'irrep': "E_9/2'", 'irrep_id': 'E9hp'},
                {
                    'formula': 'floor((2J+11)/36) + floor((2J+25)/36)',
                    'irrep': "E_11/2'",
                    'irrep_id': 'E11hp'
                },
                {
                    'formula': 'floor((2J+13)/36) + floor((2J+23)/36)',
                    'irrep': "E_13/2'",
                    'irrep_id': 'E13hp'
                },
                {
                    'formula': 'floor((2J+15)/36) + floor((2J+21)/36)',
                    'irrep': "E_15/2'",
                    'irrep_id': 'E15hp'
                },
                {
                    'formula': 'floor((2J+17)/36) + floor((2J+19)/36)',
                    'irrep': "E_17/2'",
                    'irrep_id': 'E17hp'
                },
                {
                    'formula': 'floor(2J/36) + floor((2J+1)/36) + 1',
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp'
                },
                {
                    'formula': 'floor((2J+3)/36) + floor((2J+33)/36)',
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp'
                },
                {
                    'formula': 'floor((2J+5)/36) + floor((2J+31)/36)',
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp'
                },
                {
                    'formula': 'floor((2J+7)/36) + floor((2J+29)/36)',
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp'
                },
                {'formula': 'floor((2J+9)/18)', 'irrep': "E_9/2''", 'irrep_id': 'E9hpp'},
                {
                    'formula': 'floor((2J+11)/36) + floor((2J+25)/36)',
                    'irrep': "E_11/2''",
                    'irrep_id': 'E11hpp'
                },
                {
                    'formula': 'floor((2J+13)/36) + floor((2J+23)/36)',
                    'irrep': "E_13/2''",
                    'irrep_id': 'E13hpp'
                },
                {
                    'formula': 'floor((2J+15)/36) + floor((2J+21)/36)',
                    'irrep': "E_15/2''",
                    'irrep_id': 'E15hpp'
                },
                {
                    'formula': 'floor((2J+17)/36) + floor((2J+19)/36)',
                    'irrep': "E_17/2''",
                    'irrep_id': 'E17hpp'
                }
            ],
            'parity_label_map': {
                "E_1/2'": "E_17/2''",
                "E_1/2''": "E_17/2'",
                "E_11/2'": "E_7/2''",
                "E_11/2''": "E_7/2'",
                "E_13/2'": "E_5/2''",
                "E_13/2''": "E_5/2'",
                "E_15/2'": "E_3/2''",
                "E_15/2''": "E_3/2'",
                "E_17/2'": "E_1/2''",
                "E_17/2''": "E_1/2'",
                "E_3/2'": "E_15/2''",
                "E_3/2''": "E_15/2'",
                "E_5/2'": "E_13/2''",
                "E_5/2''": "E_13/2'",
                "E_7/2'": "E_11/2''",
                "E_7/2''": "E_11/2'",
                "E_9/2'": "E_9/2''",
                "E_9/2''": "E_9/2'"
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
                    'irrep': "E_11/2'",
                    'irrep_id': 'E11hp',
                    'kappa': 1,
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
                    'irrep': "E_11/2''",
                    'irrep_id': 'E11hpp',
                    'kappa': 1,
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
                    'irrep': "E_11/2'",
                    'irrep_id': 'E11hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -11,
                    'twoJ': 13,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_13/2'",
                    'irrep_id': 'E13hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 13,
                    'twoJ': 13,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1}]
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
                    'irrep': "E_11/2''",
                    'irrep_id': 'E11hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 11,
                    'twoJ': 13,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_13/2''",
                    'irrep_id': 'E13hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -13,
                    'twoJ': 13,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1}]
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
                    'irrep': "E_11/2'",
                    'irrep_id': 'E11hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -11,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_13/2'",
                    'irrep_id': 'E13hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 13,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_15/2'",
                    'irrep_id': 'E15hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -15,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1}]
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
                    'irrep': "E_11/2''",
                    'irrep_id': 'E11hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 11,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_13/2''",
                    'irrep_id': 'E13hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -13,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': -13}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_15/2''",
                    'irrep_id': 'E15hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 15,
                    'twoJ': 15,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 15}], 'mu': 1}]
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
                    'irrep': "E_11/2'",
                    'irrep_id': 'E11hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -11,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_13/2'",
                    'irrep_id': 'E13hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 13,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_15/2'",
                    'irrep_id': 'E15hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -15,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_17/2'",
                    'irrep_id': 'E17hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 17,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 1}]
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
                    'irrep': "E_11/2''",
                    'irrep_id': 'E11hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 11,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_13/2''",
                    'irrep_id': 'E13hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -13,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_15/2''",
                    'irrep_id': 'E15hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 15,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 15}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_17/2''",
                    'irrep_id': 'E17hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -17,
                    'twoJ': 17,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -17}], 'mu': 1}]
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
                    'irrep': "E_11/2'",
                    'irrep_id': 'E11hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -11,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_13/2'",
                    'irrep_id': 'E13hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 13,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_15/2'",
                    'irrep_id': 'E15hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -15,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_17/2'",
                    'irrep_id': 'E17hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 17,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_17/2'",
                    'irrep_id': 'E17hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -19,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -19}], 'mu': 1}]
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
                    'irrep': "E_11/2''",
                    'irrep_id': 'E11hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 11,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_13/2''",
                    'irrep_id': 'E13hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -13,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': -13}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_15/2''",
                    'irrep_id': 'E15hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 15,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 15}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_17/2''",
                    'irrep_id': 'E17hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -17,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': -17}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_17/2''",
                    'irrep_id': 'E17hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 19,
                    'twoJ': 19,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'twoM': 19}], 'mu': 1}]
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
                    'irrep': "E_11/2'",
                    'irrep_id': 'E11hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -11,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_13/2'",
                    'irrep_id': 'E13hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 13,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_15/2'",
                    'irrep_id': 'E15hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -15,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_15/2'",
                    'irrep_id': 'E15hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 21,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 21}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_17/2'",
                    'irrep_id': 'E17hp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 17,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_17/2'",
                    'irrep_id': 'E17hp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -19,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -19}], 'mu': 1}]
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
                    'irrep': "E_11/2''",
                    'irrep_id': 'E11hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 11,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_13/2''",
                    'irrep_id': 'E13hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -13,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_15/2''",
                    'irrep_id': 'E15hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': 15,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 15}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_15/2''",
                    'irrep_id': 'E15hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': -21,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -21}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_17/2''",
                    'irrep_id': 'E17hpp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_twoM': -17,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': -17}], 'mu': 1}]
                },
                {
                    'dim': 1,
                    'irrep': "E_17/2''",
                    'irrep_id': 'E17hpp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_twoM': 19,
                    'twoJ': 21,
                    'vectors': [{'components': [{'e': Rational(1,1), 'twoM': 19}], 'mu': 1}]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'generating_function': {
            'denominator': [2, 36],
            'numerators': [
                {
                    'coefficients': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_1/2'",
                    'irrep_id': 'E1hp'
                },
                {
                    'coefficients': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_3/2'",
                    'irrep_id': 'E3hp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_5/2'",
                    'irrep_id': 'E5hp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_7/2'",
                    'irrep_id': 'E7hp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_9/2'",
                    'irrep_id': 'E9hp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_11/2'",
                    'irrep_id': 'E11hp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_13/2'",
                    'irrep_id': 'E13hp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_15/2'",
                    'irrep_id': 'E15hp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
                    'irrep': "E_17/2'",
                    'irrep_id': 'E17hp'
                },
                {
                    'coefficients': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_1/2''",
                    'irrep_id': 'E1hpp'
                },
                {
                    'coefficients': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_3/2''",
                    'irrep_id': 'E3hpp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_5/2''",
                    'irrep_id': 'E5hpp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_7/2''",
                    'irrep_id': 'E7hpp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_9/2''",
                    'irrep_id': 'E9hpp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_11/2''",
                    'irrep_id': 'E11hpp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_13/2''",
                    'irrep_id': 'E13hpp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
                    'irrep': "E_15/2''",
                    'irrep_id': 'E15hpp'
                },
                {
                    'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
                    'irrep': "E_17/2''",
                    'irrep_id': 'E17hpp'
                }
            ]
        },
        'integer_J': 'rotation/C9h#/subduction_basis',
        'status': 'closed-form'
    },
    'subduction_embeddings': {
        'alternative_table_count': 7,
        'count': 9,
        'embeddings': [
            {
                'class_size': 1,
                'elements': [0],
                'id': 'n00',
                'monomorphism': {'count': 1, 'determined': True, 'distinct_subductions': 1, 'map': [0], 'setting': []},
                'normal': True,
                'normalizer_order': 36,
                'preimage_node': 'n01',
                'subgroup': {'double_class': 'C1', 'index': 36, 'order': 1, 'symbol': 'C_1'},
                'transversal': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35]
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
                'normalizer_order': 36,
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
                        'irrep': 'E11hp',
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
                        'irrep': 'E13hp',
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
                        'irrep': 'E15hp',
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
                        'irrep': 'E17hp',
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
                        'irrep': 'E11hpp',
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
                        'irrep': 'E13hpp',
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
                        'irrep': 'E15hpp',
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
                        'irrep': 'E17hpp',
                        'terms': [{'irrep': 'A1h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C1', 'index': 18, 'order': 2, 'symbol': '2C_1'},
                'transversal': [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34],
                'vector_subduction': 'rotation/C9h#/subduction_embeddings/embeddings/0/subduction'
            },
            {
                'class_size': 1,
                'elements': [0, 7, 13],
                'id': 'n02',
                'monomorphism': {
                    'count': 2,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 7, 13],
                    'setting': [
                        {
                            'g_class': 'bC3',
                            'g_index': 7,
                            'g_symbol': 'bar C_3',
                            'h_index': 1,
                            'h_symbol': 'C_3'
                        }
                    ]
                },
                'normal': True,
                'normalizer_order': 36,
                'preimage_node': 'n04',
                'subgroup': {'double_class': 'C3', 'index': 12, 'order': 3, 'symbol': 'C_3'},
                'transversal': [0, 1, 2, 3, 4, 5, 18, 19, 20, 21, 22, 23]
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 1, 19, 18],
                        'setting': [
                            {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                            {
                                'g_class': 'bsh',
                                'g_index': 19,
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
                                        'irrep': '2E1h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E11hp',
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
                                'irrep': 'E13hp',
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
                                'irrep': 'E15hp',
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
                                'irrep': 'E17hp',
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
                                'irrep': 'E11hpp',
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
                                'irrep': 'E13hpp',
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
                                'irrep': 'E15hpp',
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
                                'irrep': 'E17hpp',
                                'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
                            }
                        ],
                        'vector_subduction': 'rotation/C9h#/subduction_embeddings/embeddings/1/subduction'
                    }
                ],
                'class_size': 1,
                'elements': [0, 1, 18, 19],
                'id': 'n03',
                'monomorphism': {
                    'count': 2,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 18, 19],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {
                            'g_class': 'sh',
                            'g_index': 18,
                            'g_symbol': 'sigma_h',
                            'h_index': 2,
                            'h_symbol': 'sigma_v'
                        }
                    ]
                },
                'normal': True,
                'normalizer_order': 36,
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
                                'irrep': '1E1h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E11hp',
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
                        'irrep': 'E13hp',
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
                        'irrep': 'E15hp',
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
                        'irrep': 'E17hp',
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
                        'irrep': 'E11hpp',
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
                        'irrep': 'E13hpp',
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
                        'irrep': 'E15hpp',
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
                        'irrep': 'E17hpp',
                        'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C1v', 'index': 9, 'order': 4, 'symbol': '2C_1v'},
                'transversal': [0, 2, 4, 6, 8, 10, 12, 14, 16],
                'vector_subduction': 'rotation/C9h#/subduction_embeddings/embeddings/1/subduction'
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 1, 12, 13, 6, 7],
                        'setting': [
                            {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                            {'g_class': 'C32', 'g_index': 12, 'g_symbol': 'C_3^2', 'h_index': 2, 'h_symbol': 'C_3'}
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
                                        'irrep': 'A3h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E3hp',
                                'terms': [{'irrep': 'A3h', 'multiplicity': 1}]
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
                                        'irrep': 'A3h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E9hp',
                                'terms': [{'irrep': 'A3h', 'multiplicity': 1}]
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
                                'irrep': 'E11hp',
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
                                'irrep': 'E13hp',
                                'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'A3h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E15hp',
                                'terms': [{'irrep': 'A3h', 'multiplicity': 1}]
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
                                'irrep': 'E17hp',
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
                                        'irrep': 'A3h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E3hpp',
                                'terms': [{'irrep': 'A3h', 'multiplicity': 1}]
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
                                        'irrep': 'A3h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E9hpp',
                                'terms': [{'irrep': 'A3h', 'multiplicity': 1}]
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
                                'irrep': 'E11hpp',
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
                                'irrep': 'E13hpp',
                                'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'A3h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E15hpp',
                                'terms': [{'irrep': 'A3h', 'multiplicity': 1}]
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
                                'irrep': 'E17hpp',
                                'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
                            }
                        ],
                        'vector_subduction': 'rotation/C9h#/subduction_embeddings/embeddings/2/alternative_settings/0/subduction'
                    }
                ],
                'class_size': 1,
                'elements': [0, 1, 6, 7, 12, 13],
                'id': 'n04',
                'monomorphism': {
                    'count': 2,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 6, 7, 12, 13],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {'g_class': 'C3', 'g_index': 6, 'g_symbol': 'C_3', 'h_index': 2, 'h_symbol': 'C_3'}
                    ]
                },
                'normal': True,
                'normalizer_order': 36,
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
                                'irrep': 'A3h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E3hp',
                        'terms': [{'irrep': 'A3h', 'multiplicity': 1}]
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
                                'irrep': 'A3h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E9hp',
                        'terms': [{'irrep': 'A3h', 'multiplicity': 1}]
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
                        'irrep': 'E11hp',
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
                        'irrep': 'E13hp',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A3h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E15hp',
                        'terms': [{'irrep': 'A3h', 'multiplicity': 1}]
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
                        'irrep': 'E17hp',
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
                                'irrep': 'A3h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E3hpp',
                        'terms': [{'irrep': 'A3h', 'multiplicity': 1}]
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
                                'irrep': 'A3h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E9hpp',
                        'terms': [{'irrep': 'A3h', 'multiplicity': 1}]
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
                        'irrep': 'E11hpp',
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
                        'irrep': 'E13hpp',
                        'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A3h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E15hpp',
                        'terms': [{'irrep': 'A3h', 'multiplicity': 1}]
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
                        'irrep': 'E17hpp',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C3', 'index': 6, 'order': 6, 'symbol': '2C_3'},
                'transversal': [0, 2, 4, 18, 20, 22],
                'vector_subduction': 'rotation/C9h#/subduction_embeddings/embeddings/2/subduction'
            },
            {
                'class_size': 1,
                'elements': [0, 3, 4, 7, 8, 10, 13, 14, 17],
                'id': 'n05',
                'monomorphism': {
                    'count': 2,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 3, 4, 7, 8, 10, 13, 14, 17],
                    'setting': [
                        {
                            'g_class': 'bC9',
                            'g_index': 3,
                            'g_symbol': 'bar C_9',
                            'h_index': 1,
                            'h_symbol': 'C_9'
                        }
                    ]
                },
                'normal': True,
                'normalizer_order': 36,
                'preimage_node': 'n07',
                'subgroup': {'double_class': 'C9', 'index': 4, 'order': 9, 'symbol': 'C_9'},
                'transversal': [0, 1, 18, 19]
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 1, 12, 13, 6, 7, 19, 18, 30, 31, 24, 25],
                        'setting': [
                            {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                            {'g_class': 'C32', 'g_index': 12, 'g_symbol': 'C_3^2', 'h_index': 2, 'h_symbol': 'C_3'},
                            {
                                'g_class': 'bsh',
                                'g_index': 19,
                                'g_symbol': 'bar sigma_h',
                                'h_index': 6,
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
                                        'irrep': 'E5hpp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E7hp',
                                'terms': [{'irrep': 'E5hpp', 'multiplicity': 1}]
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
                                'irrep': 'E9hp',
                                'terms': [{'irrep': 'E3hpp', 'multiplicity': 1}]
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
                                'irrep': 'E11hp',
                                'terms': [{'irrep': 'E1hpp', 'multiplicity': 1}]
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
                                'irrep': 'E13hp',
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
                                'irrep': 'E15hp',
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
                                'irrep': 'E17hp',
                                'terms': [{'irrep': 'E5hpp', 'multiplicity': 1}]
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
                                        'irrep': 'E5hp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E7hpp',
                                'terms': [{'irrep': 'E5hp', 'multiplicity': 1}]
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
                                'irrep': 'E9hpp',
                                'terms': [{'irrep': 'E3hp', 'multiplicity': 1}]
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
                                'irrep': 'E11hpp',
                                'terms': [{'irrep': 'E1hp', 'multiplicity': 1}]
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
                                'irrep': 'E13hpp',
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
                                'irrep': 'E15hpp',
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
                                'irrep': 'E17hpp',
                                'terms': [{'irrep': 'E5hp', 'multiplicity': 1}]
                            }
                        ],
                        'vector_subduction': 'rotation/C9h#/subduction_embeddings/embeddings/3/alternative_settings/0/subduction'
                    }
                ],
                'class_size': 1,
                'elements': [0, 1, 6, 7, 12, 13, 18, 19, 24, 25, 30, 31],
                'id': 'n06',
                'monomorphism': {
                    'count': 2,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 6, 7, 12, 13, 18, 19, 24, 25, 30, 31],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {'g_class': 'C3', 'g_index': 6, 'g_symbol': 'C_3', 'h_index': 2, 'h_symbol': 'C_3'},
                        {
                            'g_class': 'sh',
                            'g_index': 18,
                            'g_symbol': 'sigma_h',
                            'h_index': 6,
                            'h_symbol': 'sigma_h'
                        }
                    ]
                },
                'normal': True,
                'normalizer_order': 36,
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
                                'irrep': 'E5hp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E7hp',
                        'terms': [{'irrep': 'E5hp', 'multiplicity': 1}]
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
                        'irrep': 'E9hp',
                        'terms': [{'irrep': 'E3hp', 'multiplicity': 1}]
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
                        'irrep': 'E11hp',
                        'terms': [{'irrep': 'E1hp', 'multiplicity': 1}]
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
                        'irrep': 'E13hp',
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
                        'irrep': 'E15hp',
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
                        'irrep': 'E17hp',
                        'terms': [{'irrep': 'E5hp', 'multiplicity': 1}]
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
                                'irrep': 'E5hpp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E7hpp',
                        'terms': [{'irrep': 'E5hpp', 'multiplicity': 1}]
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
                        'irrep': 'E9hpp',
                        'terms': [{'irrep': 'E3hpp', 'multiplicity': 1}]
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
                        'irrep': 'E11hpp',
                        'terms': [{'irrep': 'E1hpp', 'multiplicity': 1}]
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
                        'irrep': 'E13hpp',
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
                        'irrep': 'E15hpp',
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
                        'irrep': 'E17hpp',
                        'terms': [{'irrep': 'E5hpp', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C3h', 'index': 3, 'order': 12, 'symbol': '2C_3h'},
                'transversal': [0, 2, 4],
                'vector_subduction': 'rotation/C9h#/subduction_embeddings/embeddings/3/subduction'
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 1, 16, 17, 14, 15, 12, 13, 10, 11, 8, 9, 6, 7, 4, 5, 2, 3],
                        'setting': [
                            {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                            {'g_class': 'C98', 'g_index': 16, 'g_symbol': 'C_9^8', 'h_index': 2, 'h_symbol': 'C_9'}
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
                                        'irrep': '2E5h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E5hp',
                                'terms': [{'irrep': '2E5h', 'multiplicity': 1}]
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
                                'irrep': 'E7hp',
                                'terms': [{'irrep': '1E7h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'A9h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E9hp',
                                'terms': [{'irrep': 'A9h', 'multiplicity': 1}]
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
                                'irrep': 'E11hp',
                                'terms': [{'irrep': '2E7h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E5h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E13hp',
                                'terms': [{'irrep': '1E5h', 'multiplicity': 1}]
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
                                'irrep': 'E15hp',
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
                                'irrep': 'E17hp',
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
                                        'irrep': '1E5h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E5hpp',
                                'terms': [{'irrep': '1E5h', 'multiplicity': 1}]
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
                                'irrep': 'E7hpp',
                                'terms': [{'irrep': '2E7h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'A9h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E9hpp',
                                'terms': [{'irrep': 'A9h', 'multiplicity': 1}]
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
                                'irrep': 'E11hpp',
                                'terms': [{'irrep': '1E7h', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E5h',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E13hpp',
                                'terms': [{'irrep': '2E5h', 'multiplicity': 1}]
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
                                'irrep': 'E15hpp',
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
                                'irrep': 'E17hpp',
                                'terms': [{'irrep': '2E1h', 'multiplicity': 1}]
                            }
                        ],
                        'vector_subduction': 'rotation/C9h#/subduction_embeddings/embeddings/4/alternative_settings/0/subduction'
                    }
                ],
                'class_size': 1,
                'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17],
                'id': 'n07',
                'monomorphism': {
                    'count': 2,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {'g_class': 'C9', 'g_index': 2, 'g_symbol': 'C_9', 'h_index': 2, 'h_symbol': 'C_9'}
                    ]
                },
                'normal': True,
                'normalizer_order': 36,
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
                                'irrep': '1E5h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E5hp',
                        'terms': [{'irrep': '1E5h', 'multiplicity': 1}]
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
                        'irrep': 'E7hp',
                        'terms': [{'irrep': '2E7h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A9h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E9hp',
                        'terms': [{'irrep': 'A9h', 'multiplicity': 1}]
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
                        'irrep': 'E11hp',
                        'terms': [{'irrep': '1E7h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E5h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E13hp',
                        'terms': [{'irrep': '2E5h', 'multiplicity': 1}]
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
                        'irrep': 'E15hp',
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
                        'irrep': 'E17hp',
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
                                'irrep': '2E5h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E5hpp',
                        'terms': [{'irrep': '2E5h', 'multiplicity': 1}]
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
                        'irrep': 'E7hpp',
                        'terms': [{'irrep': '1E7h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A9h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E9hpp',
                        'terms': [{'irrep': 'A9h', 'multiplicity': 1}]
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
                        'irrep': 'E11hpp',
                        'terms': [{'irrep': '2E7h', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E5h',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E13hpp',
                        'terms': [{'irrep': '1E5h', 'multiplicity': 1}]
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
                        'irrep': 'E15hpp',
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
                        'irrep': 'E17hpp',
                        'terms': [{'irrep': '1E1h', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C9', 'index': 2, 'order': 18, 'symbol': '2C_9'},
                'transversal': [0, 18],
                'vector_subduction': 'rotation/C9h#/subduction_embeddings/embeddings/4/subduction'
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 1, 16, 17, 14, 15, 12, 13, 10, 11, 8, 9, 6, 7, 4, 5, 2, 3, 19, 18, 34, 35, 32, 33, 30, 31, 28, 29, 26, 27, 24, 25, 22, 23, 20, 21],
                        'setting': [
                            {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                            {'g_class': 'C98', 'g_index': 16, 'g_symbol': 'C_9^8', 'h_index': 2, 'h_symbol': 'C_9'},
                            {
                                'g_class': 'bsh',
                                'g_index': 19,
                                'g_symbol': 'bar sigma_h',
                                'h_index': 18,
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
                                        'irrep': 'E11hpp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E11hp',
                                'terms': [{'irrep': 'E11hpp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E13hpp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E13hp',
                                'terms': [{'irrep': 'E13hpp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E15hpp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E15hp',
                                'terms': [{'irrep': 'E15hpp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E17hpp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E17hp',
                                'terms': [{'irrep': 'E17hpp', 'multiplicity': 1}]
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
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E11hp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E11hpp',
                                'terms': [{'irrep': 'E11hp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E13hp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E13hpp',
                                'terms': [{'irrep': 'E13hp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E15hp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E15hpp',
                                'terms': [{'irrep': 'E15hp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E17hp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'E17hpp',
                                'terms': [{'irrep': 'E17hp', 'multiplicity': 1}]
                            }
                        ],
                        'vector_subduction': 'rotation/C9h#/subduction_embeddings/embeddings/5/alternative_settings/0/subduction'
                    }
                ],
                'class_size': 1,
                'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                'id': 'n08',
                'monomorphism': {
                    'count': 2,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                    'setting': [
                        {'g_class': 'bE', 'g_index': 1, 'g_symbol': 'bar E', 'h_index': 1, 'h_symbol': 'bar E'},
                        {'g_class': 'C9', 'g_index': 2, 'g_symbol': 'C_9', 'h_index': 2, 'h_symbol': 'C_9'},
                        {
                            'g_class': 'sh',
                            'g_index': 18,
                            'g_symbol': 'sigma_h',
                            'h_index': 18,
                            'h_symbol': 'sigma_h'
                        }
                    ]
                },
                'normal': True,
                'normalizer_order': 36,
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
                                'irrep': 'E11hp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E11hp',
                        'terms': [{'irrep': 'E11hp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E13hp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E13hp',
                        'terms': [{'irrep': 'E13hp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E15hp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E15hp',
                        'terms': [{'irrep': 'E15hp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E17hp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E17hp',
                        'terms': [{'irrep': 'E17hp', 'multiplicity': 1}]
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
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E11hpp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E11hpp',
                        'terms': [{'irrep': 'E11hpp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E13hpp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E13hpp',
                        'terms': [{'irrep': 'E13hpp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E15hpp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E15hpp',
                        'terms': [{'irrep': 'E15hpp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E17hpp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'E17hpp',
                        'terms': [{'irrep': 'E17hpp', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'double_class': '2C9h', 'index': 1, 'order': 36, 'symbol': '2C_9h'},
                'transversal': [0],
                'vector_subduction': 'rotation/C9h#/subduction_embeddings/embeddings/5/subduction'
            }
        ],
        'embeddings_with_alternative_settings': 7
    },
    'subduction_parent': {
        'domain': 'half-integer J',
        'embedding': {'id': '2C_9h/standard'},
        'integer_J': 'rotation/C9h#/subduction_o3',
        'parities': {
            'g': {
                'increment': {
                    'E11hp': 2,
                    'E11hpp': 2,
                    'E13hp': 2,
                    'E13hpp': 2,
                    'E15hp': 2,
                    'E15hpp': 2,
                    'E17hp': 2,
                    'E17hpp': 2,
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
                        'E11hp': 0,
                        'E11hpp': 0,
                        'E13hp': 0,
                        'E13hpp': 0,
                        'E15hp': 0,
                        'E15hpp': 0,
                        'E17hp': 0,
                        'E17hpp': 0,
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
                        'E11hp': 0,
                        'E11hpp': 0,
                        'E13hp': 0,
                        'E13hpp': 0,
                        'E15hp': 0,
                        'E15hpp': 0,
                        'E17hp': 0,
                        'E17hpp': 0,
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
                        'E11hp': 0,
                        'E11hpp': 0,
                        'E13hp': 0,
                        'E13hpp': 0,
                        'E15hp': 0,
                        'E15hpp': 0,
                        'E17hp': 0,
                        'E17hpp': 0,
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
                        'E11hp': 0,
                        'E11hpp': 0,
                        'E13hp': 0,
                        'E13hpp': 0,
                        'E15hp': 0,
                        'E15hpp': 0,
                        'E17hp': 0,
                        'E17hpp': 0,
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
                        'E11hp': 0,
                        'E11hpp': 0,
                        'E13hp': 0,
                        'E13hpp': 0,
                        'E15hp': 0,
                        'E15hpp': 0,
                        'E17hp': 0,
                        'E17hpp': 0,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 0,
                        'E13hpp': 0,
                        'E15hp': 0,
                        'E15hpp': 0,
                        'E17hp': 0,
                        'E17hpp': 0,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 0,
                        'E15hpp': 0,
                        'E17hp': 0,
                        'E17hpp': 0,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 0,
                        'E17hpp': 0,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 0,
                        'E11hpp': 0,
                        'E13hp': 0,
                        'E13hpp': 0,
                        'E15hp': 0,
                        'E15hpp': 0,
                        'E17hp': 0,
                        'E17hpp': 0,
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
                        'E11hp': 0,
                        'E11hpp': 0,
                        'E13hp': 0,
                        'E13hpp': 0,
                        'E15hp': 0,
                        'E15hpp': 0,
                        'E17hp': 0,
                        'E17hpp': 0,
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
                        'E11hp': 0,
                        'E11hpp': 0,
                        'E13hp': 0,
                        'E13hpp': 0,
                        'E15hp': 0,
                        'E15hpp': 0,
                        'E17hp': 0,
                        'E17hpp': 0,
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
                        'E11hp': 0,
                        'E11hpp': 0,
                        'E13hp': 0,
                        'E13hpp': 0,
                        'E15hp': 0,
                        'E15hpp': 0,
                        'E17hp': 0,
                        'E17hpp': 0,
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
                        'E11hp': 0,
                        'E11hpp': 0,
                        'E13hp': 0,
                        'E13hpp': 0,
                        'E15hp': 0,
                        'E15hpp': 0,
                        'E17hp': 0,
                        'E17hpp': 0,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 0,
                        'E13hpp': 0,
                        'E15hp': 0,
                        'E15hpp': 0,
                        'E17hp': 0,
                        'E17hpp': 0,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 0,
                        'E15hpp': 0,
                        'E17hp': 0,
                        'E17hpp': 0,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 0,
                        'E17hpp': 0,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                    }
                ]
            },
            'u': {
                'increment': {
                    'E11hp': 2,
                    'E11hpp': 2,
                    'E13hp': 2,
                    'E13hpp': 2,
                    'E15hp': 2,
                    'E15hpp': 2,
                    'E17hp': 2,
                    'E17hpp': 2,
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
                        'E11hp': 0,
                        'E11hpp': 0,
                        'E13hp': 0,
                        'E13hpp': 0,
                        'E15hp': 0,
                        'E15hpp': 0,
                        'E17hp': 1,
                        'E17hpp': 1,
                        'E1hp': 0,
                        'E1hpp': 0,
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
                        'E11hp': 0,
                        'E11hpp': 0,
                        'E13hp': 0,
                        'E13hpp': 0,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
                        'E1hp': 0,
                        'E1hpp': 0,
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
                        'E11hp': 0,
                        'E11hpp': 0,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
                        'E1hp': 0,
                        'E1hpp': 0,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
                        'E1hp': 0,
                        'E1hpp': 0,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 0,
                        'E11hpp': 0,
                        'E13hp': 0,
                        'E13hpp': 0,
                        'E15hp': 0,
                        'E15hpp': 0,
                        'E17hp': 1,
                        'E17hpp': 1,
                        'E1hp': 0,
                        'E1hpp': 0,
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
                        'E11hp': 0,
                        'E11hpp': 0,
                        'E13hp': 0,
                        'E13hpp': 0,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
                        'E1hp': 0,
                        'E1hpp': 0,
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
                        'E11hp': 0,
                        'E11hpp': 0,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
                        'E1hp': 0,
                        'E1hpp': 0,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
                        'E1hp': 0,
                        'E1hpp': 0,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 1,
                        'E11hpp': 1,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 1,
                        'E13hpp': 1,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 1,
                        'E15hpp': 1,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 1,
                        'E17hpp': 1,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 2,
                        'E17hpp': 2,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 2,
                        'E15hpp': 2,
                        'E17hp': 3,
                        'E17hpp': 3,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 2,
                        'E13hpp': 2,
                        'E15hp': 3,
                        'E15hpp': 3,
                        'E17hp': 3,
                        'E17hpp': 3,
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
                        'E11hp': 2,
                        'E11hpp': 2,
                        'E13hp': 3,
                        'E13hpp': 3,
                        'E15hp': 3,
                        'E15hpp': 3,
                        'E17hp': 3,
                        'E17hpp': 3,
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
                ]
            }
        },
        'period': 18,
        'twoJ_max_tabulated': 41
    },
    'subgroup_lattice': {
        'counts': {
            'double_classes': 9,
            'double_classes_by_order': {'1': 1, '12': 1, '18': 1, '2': 1, '3': 1, '36': 1, '4': 1, '6': 1, '9': 1},
            'g_classes': 9,
            'g_classes_by_order': {'1': 1, '12': 1, '18': 1, '2': 1, '3': 1, '36': 1, '4': 1, '6': 1, '9': 1},
            'subgroups': 9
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
                'index': 3,
                'lower': 'n00',
                'upper': 'n02',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0],
                    'lower_poles': [{'kind': 'none'}],
                    'lower_symbols': ['E'],
                    'upper_elements': [0, 7, 13]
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
                    'upper_elements': [0, 1, 18, 19]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 3,
                'lower': 'n01',
                'upper': 'n04',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1],
                    'lower_poles': [{'kind': 'none'}, {'kind': 'none'}],
                    'lower_symbols': ['E', 'bar E'],
                    'upper_elements': [0, 1, 6, 7, 12, 13]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n02',
                'upper': 'n04',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 7, 13],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'bar C_3', 'bar C_3^2'],
                    'upper_elements': [0, 1, 6, 7, 12, 13]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 3,
                'lower': 'n02',
                'upper': 'n05',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 7, 13],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'bar C_3', 'bar C_3^2'],
                    'upper_elements': [0, 3, 4, 7, 8, 10, 13, 14, 17]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 3,
                'lower': 'n03',
                'upper': 'n06',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 18, 19],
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
                    'upper_elements': [0, 1, 6, 7, 12, 13, 18, 19, 24, 25, 30, 31]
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
                    'lower_elements': [0, 1, 6, 7, 12, 13],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'bar E', 'C_3', 'bar C_3', 'C_3^2', 'bar C_3^2'],
                    'upper_elements': [0, 1, 6, 7, 12, 13, 18, 19, 24, 25, 30, 31]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 3,
                'lower': 'n04',
                'upper': 'n07',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 6, 7, 12, 13],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'bar E', 'C_3', 'bar C_3', 'C_3^2', 'bar C_3^2'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]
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
                    'lower_elements': [0, 3, 4, 7, 8, 10, 13, 14, 17],
                    'lower_poles': [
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
                    'lower_symbols': ['E', 'bar C_9', 'C_9^2', 'bar C_3', 'C_9^4', 'C_9^5', 'bar C_3^2', 'C_9^7', 'bar C_9^8'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 3,
                'lower': 'n06',
                'upper': 'n08',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 6, 7, 12, 13, 18, 19, 24, 25, 30, 31],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'kind': 'none'},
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
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': [
                        'E',
                        'bar E',
                        'C_3',
                        'bar C_3',
                        'C_3^2',
                        'bar C_3^2',
                        'sigma_h',
                        'bar sigma_h',
                        'S_3',
                        'bar S_3',
                        'S_3^5',
                        'bar S_3^5'
                    ],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35]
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
                    'lower_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17],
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
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': [
                        'E',
                        'bar E',
                        'C_9',
                        'bar C_9',
                        'C_9^2',
                        'bar C_9^2',
                        'C_3',
                        'bar C_3',
                        'C_9^4',
                        'bar C_9^4',
                        'C_9^5',
                        'bar C_9^5',
                        'C_3^2',
                        'bar C_3^2',
                        'C_9^7',
                        'bar C_9^7',
                        'C_9^8',
                        'bar C_9^8'
                    ],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35]
                }
            }
        ],
        'nodes': [
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                    'node': 'n08'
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
                'index': 36,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                    'node': 'n08'
                },
                'normalizer_order': 36,
                'order': 1
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                    'node': 'n08'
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
                'index': 18,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                    'node': 'n08'
                },
                'normalizer_order': 36,
                'order': 2
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                    'node': 'n08'
                },
                'class_size': 1,
                'double_class': 'C3',
                'double_symbol': 'C_3',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 7, 13]}],
                    'representative': {
                        'class_ids': ['E', 'bC3', 'bC32'],
                        'elements': [0, 7, 13],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'bar C_3', 'bar C_3^2']
                    }
                },
                'id': 'n02',
                'index': 12,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                    'node': 'n08'
                },
                'normalizer_order': 36,
                'order': 3
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                    'node': 'n08'
                },
                'class_size': 1,
                'double_class': '2C1v',
                'double_symbol': '2C_s',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 1, 18, 19]}],
                    'representative': {
                        'class_ids': ['E', 'bE', 'bsh', 'sh'],
                        'elements': [0, 1, 18, 19],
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
                'index': 9,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                    'node': 'n08'
                },
                'normalizer_order': 36,
                'order': 4
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                    'node': 'n08'
                },
                'class_size': 1,
                'double_class': '2C3',
                'double_symbol': '2C_3',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 1, 6, 7, 12, 13]}],
                    'representative': {
                        'class_ids': ['C3', 'C32', 'E', 'bC3', 'bC32', 'bE'],
                        'elements': [0, 1, 6, 7, 12, 13],
                        'poles': [
                            {'kind': 'none'},
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'bar E', 'C_3', 'bar C_3', 'C_3^2', 'bar C_3^2']
                    }
                },
                'id': 'n04',
                'index': 6,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                    'node': 'n08'
                },
                'normalizer_order': 36,
                'order': 6
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                    'node': 'n08'
                },
                'class_size': 1,
                'double_class': 'C9',
                'double_symbol': 'C_9',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [0, 3, 4, 7, 8, 10, 13, 14, 17]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C92', 'C94', 'C95', 'C97', 'E', 'bC3', 'bC32', 'bC9', 'bC98'],
                        'elements': [0, 3, 4, 7, 8, 10, 13, 14, 17],
                        'poles': [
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
                        'symbols': ['E', 'bar C_9', 'C_9^2', 'bar C_3', 'C_9^4', 'C_9^5', 'bar C_3^2', 'C_9^7', 'bar C_9^8']
                    }
                },
                'id': 'n05',
                'index': 4,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                    'node': 'n08'
                },
                'normalizer_order': 36,
                'order': 9
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                    'node': 'n08'
                },
                'class_size': 1,
                'double_class': '2C3h',
                'double_symbol': '2C_3h',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [0, 1, 6, 7, 12, 13, 18, 19, 24, 25, 30, 31]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C3', 'C32', 'E', 'S3', 'S35', 'bC3', 'bC32', 'bE', 'bS3', 'bS35', 'bsh', 'sh'],
                        'elements': [0, 1, 6, 7, 12, 13, 18, 19, 24, 25, 30, 31],
                        'poles': [
                            {'kind': 'none'},
                            {'kind': 'none'},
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
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': [
                            'E',
                            'bar E',
                            'C_3',
                            'bar C_3',
                            'C_3^2',
                            'bar C_3^2',
                            'sigma_h',
                            'bar sigma_h',
                            'S_3',
                            'bar S_3',
                            'S_3^5',
                            'bar S_3^5'
                        ]
                    }
                },
                'id': 'n06',
                'index': 3,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                    'node': 'n08'
                },
                'normalizer_order': 36,
                'order': 12
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                    'node': 'n08'
                },
                'class_size': 1,
                'double_class': '2C9',
                'double_symbol': '2C_9',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]
                        }
                    ],
                    'representative': {
                        'class_ids': [
                            'C3',
                            'C32',
                            'C9',
                            'C92',
                            'C94',
                            'C95',
                            'C97',
                            'C98',
                            'E',
                            'bC3',
                            'bC32',
                            'bC9',
                            'bC92',
                            'bC94',
                            'bC95',
                            'bC97',
                            'bC98',
                            'bE'
                        ],
                        'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17],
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
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': [
                            'E',
                            'bar E',
                            'C_9',
                            'bar C_9',
                            'C_9^2',
                            'bar C_9^2',
                            'C_3',
                            'bar C_3',
                            'C_9^4',
                            'bar C_9^4',
                            'C_9^5',
                            'bar C_9^5',
                            'C_3^2',
                            'bar C_3^2',
                            'C_9^7',
                            'bar C_9^7',
                            'C_9^8',
                            'bar C_9^8'
                        ]
                    }
                },
                'id': 'n07',
                'index': 2,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                    'node': 'n08'
                },
                'normalizer_order': 36,
                'order': 18
            },
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                    'node': 'n08'
                },
                'class_size': 1,
                'double_class': '2C9h',
                'double_symbol': '2C_9h',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35]
                        }
                    ],
                    'representative': {
                        'class_ids': [
                            'C3',
                            'C32',
                            'C9',
                            'C92',
                            'C94',
                            'C95',
                            'C97',
                            'C98',
                            'E',
                            'S3',
                            'S35',
                            'S9',
                            'S911',
                            'S913',
                            'S917',
                            'S95',
                            'S97',
                            'bC3',
                            'bC32',
                            'bC9',
                            'bC92',
                            'bC94',
                            'bC95',
                            'bC97',
                            'bC98',
                            'bE',
                            'bS3',
                            'bS35',
                            'bS9',
                            'bS911',
                            'bS913',
                            'bS917',
                            'bS95',
                            'bS97',
                            'bsh',
                            'sh'
                        ],
                        'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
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
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': [
                            'E',
                            'bar E',
                            'C_9',
                            'bar C_9',
                            'C_9^2',
                            'bar C_9^2',
                            'C_3',
                            'bar C_3',
                            'C_9^4',
                            'bar C_9^4',
                            'C_9^5',
                            'bar C_9^5',
                            'C_3^2',
                            'bar C_3^2',
                            'C_9^7',
                            'bar C_9^7',
                            'C_9^8',
                            'bar C_9^8',
                            'sigma_h',
                            'bar sigma_h',
                            'S_9',
                            'bar S_9',
                            'S_9^11',
                            'bar S_9^11',
                            'S_3',
                            'bar S_3',
                            'S_9^13',
                            'bar S_9^13',
                            'S_9^5',
                            'bar S_9^5',
                            'S_3^5',
                            'bar S_3^5',
                            'S_9^7',
                            'bar S_9^7',
                            'S_9^17',
                            'bar S_9^17'
                        ]
                    }
                },
                'id': 'n08',
                'index': 1,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
                    'node': 'n08'
                },
                'normalizer_order': 36,
                'order': 36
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
                'axial': {
                    'denominator': [1, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                'axial': {
                    'denominator': [1, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                'axial': {
                    'denominator': [1, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                'axial': {
                    'denominator': [1, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                'axial': {
                    'denominator': [1, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
            'level': 'E11hp',
            'series': {
                'axial': {
                    'denominator': [1, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
            'level': 'E13hp',
            'series': {
                'axial': {
                    'denominator': [1, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
            'level': 'E15hp',
            'series': {
                'axial': {
                    'denominator': [1, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
            'level': 'E17hp',
            'series': {
                'axial': {
                    'denominator': [1, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                'axial': {
                    'denominator': [1, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                'axial': {
                    'denominator': [1, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                'axial': {
                    'denominator': [1, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                'axial': {
                    'denominator': [1, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                'axial': {
                    'denominator': [1, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
            'level': 'E11hpp',
            'series': {
                'axial': {
                    'denominator': [1, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
            'level': 'E13hpp',
            'series': {
                'axial': {
                    'denominator': [1, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
            'level': 'E15hpp',
            'series': {
                'axial': {
                    'denominator': [1, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
            'level': 'E17hpp',
            'series': {
                'axial': {
                    'denominator': [1, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 10, '1,2': 0, '1,3': 22, '2,1': 0, '2,2': 28, '3,1': 22},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 16, '2,2': 28, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 10, '1,2': 16, '1,3': 22, '2,1': 16, '2,2': 28, '3,1': 22},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial': {
                    'denominator': [1, 1, 18],
                    'numerator': [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 0, 4]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 28, '1,2': 0, '1,3': 74, '2,1': 0, '2,2': 92, '3,1': 74},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 50, '2,2': 92, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 28, '1,2': 50, '1,3': 74, '2,1': 50, '2,2': 92, '3,1': 74},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial': {
                    'denominator': [1, 1, 18],
                    'numerator': [4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 4]
                },
                'polar': {'denominator': [2, 2, 9], 'numerator': [4, 0, 10, 0, 2, 0, 0, 6, 0, 10]}
            }
        }
    ]
}
