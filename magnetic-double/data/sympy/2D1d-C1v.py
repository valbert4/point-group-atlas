# 2D1d-C1v (2D_1d(C_1v)): data/json/2D1d-C1v.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': True,
            'class': 'C2',
            'element_order': 2,
            'inverse_class': 'C2',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'bC2',
            'element_order': 2,
            'inverse_class': 'bC2',
            'power_map': 'E'
        },
        {
            'ambivalent': False,
            'class': 'i',
            'element_order': 4,
            'inverse_class': 'bi',
            'power_map': 'bE'
        },
        {
            'ambivalent': False,
            'class': 'bi',
            'element_order': 4,
            'inverse_class': 'i',
            'power_map': 'bE'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['Ap', 'App', '1E1h'],
        'kind': 'table',
        'products': [
            {
                'a': 'Ap',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C1v#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': '1E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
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
                'a': '1E1h',
                'b': '1E1h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ap',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Ap',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'App',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'exchange-symmetric, row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'App',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric, row order'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [[Rational(2,1), Rational(-2,1), Rational(0,1)]],
        'classes': [['E'], ['bE'], ['sv', 'bsv']],
        'rows': [['1E1h', '2E1h']]
    },
    'corepresentations': [{'case': 'c', 'indicator': 0, 'irrep': '1E1h', 'partner': '2E1h'}],
    'frame': 'magnetic/D1d-C1v#/frame',
    'fusion': {
        'corepresentations': ['Ap', 'App', '1E1h'],
        'products': [
            {
                'a': 'Ap',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E1h',
                'terms': [
                    {'corepresentation': 'Ap', 'multiplicity': 2},
                    {'corepresentation': 'App', 'multiplicity': 2}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2D1d#',
        'H': 'double/2C1v#',
        'abstract_type': 'double/2D1d#/group/abstract_type',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/D1d-C1v#',
        'gap_smallgroup_id': 'double/2D1d#/group/gap_smallgroup_id',
        'hermann_mauguin': "^d2'/m",
        'magnetic_type': 'III',
        'node': 'n06',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2D_infh1'"},
        'symbol': '2D_1d(C_1v)'
    },
    'level_operators': [
        {
            'corepresentation': '1E1h',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'irrep': 'Au', 'multiplicity': 2},
                {'irrep': 'Bu', 'multiplicity': 1}
            ]
        }
    ],
    'monomorphism': {'map': [0, 1, 6, 7]},
    'representative': 2,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C2', 'elements': [2], 'sign': -1},
        {'class': 'bC2', 'elements': [3], 'sign': -1},
        {'class': 'i', 'elements': [4], 'sign': -1},
        {'class': 'bi', 'elements': [5], 'sign': -1},
        {'class': 'sd', 'elements': [6], 'sign': 1},
        {'class': 'bsd', 'elements': [7], 'sign': 1}
    ],
    'splitting': [
        {'irrep': '1E1hg', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]},
        {'irrep': '1E1hu', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]}
    ],
    'subduction_corepresentations': {
        'g': [{'1E1h': 1}, {'1E1h': 2}, {'1E1h': 3}, {'1E1h': 4}, {'1E1h': 5}, {'1E1h': 6}, {'1E1h': 7}],
        'twoJ_max': 13,
        'u': [{'1E1h': 1}, {'1E1h': 2}, {'1E1h': 3}, {'1E1h': 4}, {'1E1h': 5}, {'1E1h': 6}, {'1E1h': 7}]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D1d-C1v#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n07',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n07',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n07',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n07',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n07',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n07',
                'order': 4,
                'record': 'magnetic-double/2S2-C1#',
                'symbol': '2S_2(C_1)'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n07',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n04', 'n05', 'n06'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n07',
                'order': 8,
                'record': 'magnetic-double/2C2h-C1v#',
                'symbol': '2C_2h(C_1v)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'Ap', 'multiplicity': 1}],
            'corepresentation': '1E1h',
            'symmetrized_cube': [{'corepresentation': '1E1h', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'Ap', 'multiplicity': 1},
                {'corepresentation': 'App', 'multiplicity': 2}
            ]
        }
    ],
    'unitary_irreps': 'double/2C1v#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D1d-C1v#/corepresentations',
    'vector_products': 'magnetic/D1d-C1v#/fusion'
}
