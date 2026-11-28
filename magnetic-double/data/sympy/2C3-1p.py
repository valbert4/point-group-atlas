# 2C3-1p (2C_31'): data/json/2C3-1p.json as a Python dict of SymPy values.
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
            'ambivalent': False,
            'class': 'C3',
            'element_order': 12,
            'inverse_class': 'bC32',
            'power_map': 'C32'
        },
        {
            'ambivalent': False,
            'class': 'bC3',
            'element_order': 12,
            'inverse_class': 'C32',
            'power_map': 'C32'
        },
        {
            'ambivalent': False,
            'class': 'C32',
            'element_order': 12,
            'inverse_class': 'bC3',
            'power_map': 'C3'
        },
        {
            'ambivalent': False,
            'class': 'bC32',
            'element_order': 12,
            'inverse_class': 'C3',
            'power_map': 'C3'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A', '1E1', 'A3h', '1E1h'],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': 'A3h',
                'couplings': [
                    {
                        'c': 'A3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': 'A3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': 'A3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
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
                'a': 'A3h',
                'b': 'A3h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A',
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
                        'c': 'A',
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
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A',
                        'kappa': 3,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric, row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A',
                        'kappa': 4,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    }
                ]
            },
            {
                'a': 'A3h',
                'b': '1E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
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
                        'N': Rational(2,1),
                        'c': 'A',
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
                        'c': 'A',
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
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [
            [Rational(2,1), Rational(-2,1), Rational(-2,1), Rational(2,1)],
            [Rational(2,1), Rational(-2,1), Rational(1,1), Rational(-1,1)]
        ],
        'classes': [['E'], ['bE'], ['C3', 'C32'], ['bC3', 'bC32']],
        'rows': [['A3h', 'A3h'], ['1E1h', '2E1h']]
    },
    'corepresentations': [
        {
            'N': 'double/2C3#/clebsch_gordan/products/9/couplings/0',
            'case': 'b',
            'irrep': 'A3h'
        },
        {'case': 'c', 'irrep': '1E1h', 'partner': '2E1h'}
    ],
    'fusion': {
        'corepresentations': ['A', '1E1', 'A3h', '1E1h'],
        'products': [
            {'a': 'A', 'b': 'A3h', 'terms': [{'corepresentation': 'A3h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E1h', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]},
            {
                'a': '1E1',
                'b': 'A3h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 2}]
            },
            {
                'a': '1E1',
                'b': '1E1h',
                'terms': [
                    {'corepresentation': 'A3h', 'multiplicity': 1},
                    {'corepresentation': '1E1h', 'multiplicity': 1}
                ]
            },
            {'a': 'A3h', 'b': 'A3h', 'terms': [{'corepresentation': 'A', 'multiplicity': 4}]},
            {
                'a': 'A3h',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 2}]
            },
            {
                'a': '1E1h',
                'b': '1E1h',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E1', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2C3#',
        'abstract_type': 'Z_12',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/C3-1p#',
        'gap_smallgroup_id': [12, 2],
        'hermann_mauguin': "^d31'",
        'magnetic_type': 'II',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2D_infh1'"},
        'symbol': "2C_31'"
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'subduction_corepresentations': {
        'g': [
            {'1E1h': 1, 'A3h': 0},
            {'1E1h': 1, 'A3h': 1},
            {'1E1h': 2, 'A3h': 1},
            {'1E1h': 3, 'A3h': 1},
            {'1E1h': 3, 'A3h': 2},
            {'1E1h': 4, 'A3h': 2},
            {'1E1h': 5, 'A3h': 2}
        ],
        'twoJ_max': 13,
        'u': [
            {'1E1h': 1, 'A3h': 0},
            {'1E1h': 1, 'A3h': 1},
            {'1E1h': 2, 'A3h': 1},
            {'1E1h': 3, 'A3h': 1},
            {'1E1h': 3, 'A3h': 2},
            {'1E1h': 4, 'A3h': 2},
            {'1E1h': 5, 'A3h': 2}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/C3-1p#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n05',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n05',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n05',
                'order': 3,
                'record': 'double/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n03',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n05',
                'order': 4,
                'record': 'magnetic-double/2C1-1p#',
                'symbol': "2C_11'"
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n01', 'n02'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n05',
                'order': 6,
                'record': 'double/2C3#',
                'symbol': '2C_3'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n03', 'n04'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n05',
                'order': 12,
                'record': 'magnetic-double/2C3-1p#',
                'symbol': "2C_31'"
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': 'A3h',
            'symmetrized_cube': [{'corepresentation': 'A3h', 'multiplicity': 2}],
            'symmetrized_square': [{'corepresentation': 'A', 'multiplicity': 3}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1E1h',
            'symmetrized_cube': [
                {'corepresentation': 'A3h', 'multiplicity': 1},
                {'corepresentation': '1E1h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E1', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2C3#/character_table/irreps',
    'vector_corepresentations': 'magnetic/C3-1p#/corepresentations',
    'vector_products': 'magnetic/C3-1p#/fusion'
}
