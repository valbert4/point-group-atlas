# 2D2d-C2v (2D_2d(C_2v)): data/json/2D2d-C2v.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': True,
            'class': 'C2p',
            'element_order': 2,
            'inverse_class': 'C2p',
            'power_map': 'E'
        },
        {
            'ambivalent': False,
            'class': 'S4',
            'element_order': 8,
            'inverse_class': 'bS4',
            'power_map': 'C2'
        },
        {
            'ambivalent': False,
            'class': 'bS4',
            'element_order': 8,
            'inverse_class': 'S4',
            'power_map': 'C2'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A1', 'A2', 'B1', 'E1h'],
        'kind': 'table',
        'products': [
            {
                'a': 'A1',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2v#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2v#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(-1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'E1h',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(4,1),
                        'c': 'A2',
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
                        'separation': 'unique'
                    },
                    {
                        'c': 'B1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2v#/clebsch_gordan/products/4/couplings/2',
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [[Rational(2,1), Rational(-2,1), Rational(0,1), Rational(0,1)]],
        'classes': [['E'], ['bE'], ['C2'], ['sv', 'sd']],
        'rows': [['E1h']]
    },
    'corepresentations': [
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [Rational(1,1), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E1h'
        }
    ],
    'frame': 'magnetic/D2d-C2v#/frame',
    'fusion': {
        'corepresentations': ['A1', 'A2', 'B1', 'E1h'],
        'products': [
            {'a': 'A1', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'B1', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 2}]},
            {
                'a': 'E1h',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'B1', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2D2d#',
        'H': 'double/2C2v#',
        'abstract_type': 'QD_16',
        'centralizer': {'normalizer_index': 8, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D2d-C2v#',
        'gap_smallgroup_id': [16, 8],
        'hermann_mauguin': "^d-4'2'm",
        'magnetic_type': 'III',
        'node': 'n07',
        'normalizer': {'index': 4, 'symbol': "2D_4h1'"},
        'symbol': '2D_2d(C_2v)'
    },
    'level_operators': [
        {
            'corepresentation': 'E1h',
            'terms': [
                {'irrep': 'A1', 'multiplicity': 1},
                {'irrep': 'B1', 'multiplicity': 1},
                {'irrep': 'E1', 'multiplicity': 1}
            ]
        }
    ],
    'monomorphism': {'map': [0, 1, 2, 3, 13, 12, 14, 15]},
    'representative': 4,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C2', 'elements': [2, 3], 'sign': 1},
        {'class': 'C2p', 'elements': [4, 5, 6, 7], 'sign': -1},
        {'class': 'S4', 'elements': [8, 10], 'sign': -1},
        {'class': 'bS4', 'elements': [9, 11], 'sign': -1},
        {'class': 'sd', 'elements': [12, 13, 14, 15], 'sign': 1}
    ],
    'splitting': [
        {'irrep': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
        {'irrep': 'E3h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]}
    ],
    'subduction_corepresentations': {
        'g': [{'E1h': 1}, {'E1h': 2}, {'E1h': 3}, {'E1h': 4}, {'E1h': 5}, {'E1h': 6}, {'E1h': 7}],
        'twoJ_max': 13,
        'u': [{'E1h': 1}, {'E1h': 2}, {'E1h': 3}, {'E1h': 4}, {'E1h': 5}, {'E1h': 6}, {'E1h': 7}]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D2d-C2v#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n09',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n09',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n04',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n04',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n03',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n09',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n04',
                'class_size': 2,
                'covers': ['n01', 'n02'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n06',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n05',
                'class_size': 2,
                'covers': ['n01'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n08',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n03', 'n04'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n09',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n03'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n09',
                'order': 8,
                'record': 'magnetic-double/2S4-C2#',
                'symbol': '2S_4(C_2)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n03', 'n05'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n09',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n06', 'n07', 'n08'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n09',
                'order': 16,
                'record': 'magnetic-double/2D2d-C2v#',
                'symbol': '2D_2d(C_2v)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E1h',
            'symmetrized_cube': [{'corepresentation': 'E1h', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'B1', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2C2v#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D2d-C2v#/corepresentations',
    'vector_products': 'magnetic/D2d-C2v#/fusion'
}
