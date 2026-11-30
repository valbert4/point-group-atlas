# 2S4-C2 (2S_4(C_2)): data/json/2S4-C2.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': False,
            'class': 'S4',
            'element_order': 8,
            'inverse_class': 'bS43',
            'power_map': 'C2'
        },
        {
            'ambivalent': False,
            'class': 'bS4',
            'element_order': 8,
            'inverse_class': 'S43',
            'power_map': 'C2'
        },
        {
            'ambivalent': False,
            'class': 'S43',
            'element_order': 8,
            'inverse_class': 'bS4',
            'power_map': 'bC2'
        },
        {
            'ambivalent': False,
            'class': 'bS43',
            'element_order': 8,
            'inverse_class': 'S4',
            'power_map': 'bC2'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A', 'B', '1E1h'],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E1h',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': Rational(4,1),
                        'c': 'A',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [[Rational(2,1), Rational(-2,1), Rational(0,1)]],
        'classes': [['E'], ['bE'], ['C2', 'bC2']],
        'rows': [['1E1h', '2E1h']]
    },
    'corepresentations': [{'case': 'c', 'indicator': 0, 'irrep': '1E1h', 'partner': '2E1h'}],
    'frame': 'magnetic/S4-C2#/frame',
    'fusion': {
        'corepresentations': ['A', 'B', '1E1h'],
        'products': [
            {'a': 'A', 'b': '1E1h', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E1h', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 2}]},
            {
                'a': '1E1h',
                'b': '1E1h',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': 'B', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2S4#',
        'H': 'double/2C2#',
        'abstract_type': 'double/2S4#/group/abstract_type',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/S4-C2#',
        'gap_smallgroup_id': 'double/2S4#/group/gap_smallgroup_id',
        'hermann_mauguin': "^d-4'",
        'magnetic_type': 'III',
        'node': 'n02',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2D_infh1'"},
        'symbol': '2S_4(C_2)'
    },
    'level_operators': [
        {
            'corepresentation': '1E1h',
            'terms': [
                {'irrep': 'A', 'multiplicity': 1},
                {'irrep': 'B', 'multiplicity': 1},
                {'irrep': '1E1', 'multiplicity': 1}
            ]
        }
    ],
    'monomorphism': {'map': [0, 1, 2, 3]},
    'representative': 4,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C2', 'elements': [2], 'sign': 1},
        {'class': 'bC2', 'elements': [3], 'sign': 1},
        {'class': 'S4', 'elements': [4], 'sign': -1},
        {'class': 'bS4', 'elements': [5], 'sign': -1},
        {'class': 'S43', 'elements': [6], 'sign': -1},
        {'class': 'bS43', 'elements': [7], 'sign': -1}
    ],
    'splitting': [
        {'irrep': '1E1h', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]},
        {'irrep': '1E3h', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]}
    ],
    'subduction_corepresentations': {
        'g': [{'1E1h': 1}, {'1E1h': 2}, {'1E1h': 3}, {'1E1h': 4}, {'1E1h': 5}, {'1E1h': 6}, {'1E1h': 7}],
        'twoJ_max': 13,
        'u': [{'1E1h': 1}, {'1E1h': 2}, {'1E1h': 3}, {'1E1h': 4}, {'1E1h': 5}, {'1E1h': 6}, {'1E1h': 7}]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/S4-C2#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n03',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n03',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n03',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n03',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n03',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n02',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n03',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n03',
                'class_size': 1,
                'covers': ['n02'],
                'id': 'n03',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n03',
                'order': 8,
                'record': 'magnetic-double/2S4-C2#',
                'symbol': '2S_4(C_2)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1E1h',
            'symmetrized_cube': [{'corepresentation': '1E1h', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': 'B', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2C2#/character_table/irreps',
    'vector_corepresentations': 'magnetic/S4-C2#/corepresentations',
    'vector_products': 'magnetic/S4-C2#/fusion'
}
