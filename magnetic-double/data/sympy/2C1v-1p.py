# 2C1v-1p (2C_1v1'): data/json/2C1v-1p.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': False,
            'class': 'E',
            'element_order': 4,
            'inverse_class': 'bE',
            'power_map': 'bE'
        },
        {
            'ambivalent': False,
            'class': 'bE',
            'element_order': 4,
            'inverse_class': 'E',
            'power_map': 'bE'
        },
        {
            'ambivalent': True,
            'class': 'sv',
            'element_order': 2,
            'inverse_class': 'sv',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'bsv',
            'element_order': 2,
            'inverse_class': 'bsv',
            'power_map': 'E'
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
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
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
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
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
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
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
    'corepresentations': [{'case': 'c', 'irrep': '1E1h', 'partner': '2E1h'}],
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
        'G': 'double/2C1v#',
        'abstract_type': 'Z_4 x Z_2',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/C1v-1p#',
        'gap_smallgroup_id': [8, 2],
        'hermann_mauguin': "^dm1'",
        'magnetic_type': 'II',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2D_infh1'"},
        'symbol': "2C_1v1'"
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'subduction_corepresentations': {
        'g': [{'1E1h': 1}, {'1E1h': 2}, {'1E1h': 3}, {'1E1h': 4}, {'1E1h': 5}, {'1E1h': 6}, {'1E1h': 7}],
        'twoJ_max': 13,
        'u': [{'1E1h': 1}, {'1E1h': 2}, {'1E1h': 3}, {'1E1h': 4}, {'1E1h': 5}, {'1E1h': 6}, {'1E1h': 7}]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/C1v-1p#/subgroup_lattice',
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
                'node': 'n03',
                'normal': True,
                'normalizer': 'n07',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n07',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n07',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n07',
                'order': 4,
                'record': 'magnetic-double/2C1-1p#',
                'symbol': "2C_11'"
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n07',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n04', 'n05', 'n06'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n07',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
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
    'vector_corepresentations': 'magnetic/C1v-1p#/corepresentations',
    'vector_products': 'magnetic/C1v-1p#/fusion'
}
