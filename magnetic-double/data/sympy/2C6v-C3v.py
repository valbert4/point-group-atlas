# 2C6v-C3v (2C_6v(C_3v)): data/json/2C6v-C3v.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': False,
            'class': 'C6',
            'element_order': 6,
            'inverse_class': 'bC6',
            'power_map': 'bC3'
        },
        {
            'ambivalent': False,
            'class': 'bC6',
            'element_order': 6,
            'inverse_class': 'C6',
            'power_map': 'bC3'
        },
        {
            'ambivalent': True,
            'class': 'C2',
            'element_order': 2,
            'inverse_class': 'C2',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'sv',
            'element_order': 2,
            'inverse_class': 'sv',
            'power_map': 'E'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A1', 'A2', 'E1', 'E1h', '1E3h', '2E3h'],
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
                        'pointer': 'double/2C3v#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3v#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3v#/clebsch_gordan/products/2/couplings/0',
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
                        'phase': 'i',
                        'pointer': 'double/2C3v#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3v#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3v#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': Rational(3,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(4,1),
                        'c': '1E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(4,1),
                        'c': '2E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': '1E3h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': '2E3h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 1
                                    }
                                ]
                            }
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
                        'N': Rational(6,1),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3v#/clebsch_gordan/products/9/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': '1E3h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': '2E3h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3v#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3v#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3v#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [
            [
                Rational(2,1),
                Rational(-2,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
            ]
        ],
        'classes': [['E'], ['bE'], ['C3'], ['bC3'], ['sv'], ['bsv']],
        'rows': [['E1h'], ['1E3h'], ['2E3h']]
    },
    'corepresentations': [
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,3)))],
                    [Rational(1,1), Rational(0,1)]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E1h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E3h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E3h'
        }
    ],
    'frame': 'magnetic/C6v-C3v#/frame',
    'fusion': {
        'corepresentations': ['A1', 'A2', 'E1', 'E1h', '1E3h', '2E3h'],
        'products': [
            {'a': 'A1', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {
                'a': 'A1',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': 'A1',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {'a': 'A2', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {
                'a': 'A2',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': 'A2',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': 'E1',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': '1E3h', 'multiplicity': 1},
                    {'corepresentation': '2E3h', 'multiplicity': 1}
                ]
            },
            {'a': 'E1', 'b': '1E3h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'E1', 'b': '2E3h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {
                'a': 'E1h',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E1', 'multiplicity': 1}
                ]
            },
            {'a': 'E1h', 'b': '1E3h', 'terms': [{'corepresentation': 'E1', 'multiplicity': 1}]},
            {'a': 'E1h', 'b': '2E3h', 'terms': [{'corepresentation': 'E1', 'multiplicity': 1}]},
            {
                'a': '1E3h',
                'b': '1E3h',
                'terms': [{'corepresentation': 'A2', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '2E3h',
                'terms': [{'corepresentation': 'A1', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E3h',
                'terms': [{'corepresentation': 'A2', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'double/2C6v#',
        'H': 'double/2C3v#',
        'abstract_type': '(Z_6 x Z_2) : Z_2',
        'centralizer': {'normalizer_index': 12, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/C6v-C3v#',
        'gap_smallgroup_id': [24, 8],
        'hermann_mauguin': "^d6'mm'",
        'magnetic_type': 'III',
        'node': 'n10',
        'normalizer': {'index': 4, 'symbol': "2D_6h1'"},
        'symbol': '2C_6v(C_3v)'
    },
    'level_operators': [
        {
            'corepresentation': 'E1h',
            'terms': [
                {'irrep': 'A1', 'multiplicity': 1},
                {'irrep': 'B1', 'multiplicity': 1},
                {'irrep': 'E2', 'multiplicity': 1}
            ]
        }
    ],
    'monomorphism': {'map': [0, 1, 6, 7, 8, 9, 19, 18, 20, 21, 23, 22]},
    'representative': 2,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C6', 'elements': [2, 4], 'sign': -1},
        {'class': 'bC6', 'elements': [3, 5], 'sign': -1},
        {'class': 'C3', 'elements': [6, 8], 'sign': 1},
        {'class': 'bC3', 'elements': [7, 9], 'sign': 1},
        {'class': 'C2', 'elements': [10, 11], 'sign': -1},
        {'class': 'sv', 'elements': [12, 13, 14, 15, 16, 17], 'sign': -1},
        {'class': 'sd', 'elements': [18, 19, 20, 21, 22, 23], 'sign': 1}
    ],
    'splitting': [
        {'irrep': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
        {
            'irrep': 'E3h',
            'terms': [
                {'corepresentation': '1E3h', 'multiplicity': 1},
                {'corepresentation': '2E3h', 'multiplicity': 1}
            ]
        },
        {'irrep': 'E5h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]}
    ],
    'subduction_corepresentations': {
        'g': [
            {'1E3h': 0, '2E3h': 0, 'E1h': 1},
            {'1E3h': 1, '2E3h': 1, 'E1h': 1},
            {'1E3h': 1, '2E3h': 1, 'E1h': 2},
            {'1E3h': 1, '2E3h': 1, 'E1h': 3},
            {'1E3h': 2, '2E3h': 2, 'E1h': 3},
            {'1E3h': 2, '2E3h': 2, 'E1h': 4},
            {'1E3h': 2, '2E3h': 2, 'E1h': 5}
        ],
        'twoJ_max': 13,
        'u': [
            {'1E3h': 0, '2E3h': 0, 'E1h': 1},
            {'1E3h': 1, '2E3h': 1, 'E1h': 1},
            {'1E3h': 1, '2E3h': 1, 'E1h': 2},
            {'1E3h': 1, '2E3h': 1, 'E1h': 3},
            {'1E3h': 2, '2E3h': 2, 'E1h': 3},
            {'1E3h': 2, '2E3h': 2, 'E1h': 4},
            {'1E3h': 2, '2E3h': 2, 'E1h': 5}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/C6v-C3v#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n15',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n12',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n12',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n06',
                'class_size': 6,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n06',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n12',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 3,
                'record': 'double/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n12',
                'class_size': 1,
                'covers': ['n01', 'n02'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n06',
                'class_size': 3,
                'covers': ['n01', 'n03'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n11',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n07',
                'class_size': 3,
                'covers': ['n01'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n11',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n12',
                'class_size': 1,
                'covers': ['n01', 'n04'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 6,
                'record': 'double/2C3#',
                'symbol': '2C_3'
            },
            {
                'centralizer': 'n12',
                'class_size': 2,
                'covers': ['n02', 'n04'],
                'id': 'n09',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n12',
                'order': 6,
                'record': 'magnetic-double/C6-C3#',
                'symbol': 'C_6(C_3)'
            },
            {
                'centralizer': 'n01',
                'class_size': 2,
                'covers': ['n03', 'n04'],
                'id': 'n10',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n13',
                'order': 6,
                'record': 'magnetic-double/C3v-C3#',
                'symbol': 'C_3v(C_3)'
            },
            {
                'centralizer': 'n01',
                'class_size': 3,
                'covers': ['n05', 'n06', 'n07'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n11',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n12',
                'class_size': 1,
                'covers': ['n05', 'n08', 'n09'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n15',
                'order': 12,
                'record': 'magnetic-double/2C6-C3#',
                'symbol': '2C_6(C_3)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n06', 'n08', 'n10'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n15',
                'order': 12,
                'record': 'magnetic-double/2C3v-C3#',
                'symbol': '2C_3v(C_3)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n07', 'n08'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n15',
                'order': 12,
                'record': 'double/2C3v#',
                'symbol': '2C_3v'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n11', 'n12', 'n13', 'n14'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n15',
                'order': 24,
                'record': 'magnetic-double/2C6v-C3v#',
                'symbol': '2C_6v(C_3v)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E1h',
            'symmetrized_cube': [
                {'corepresentation': 'E1h', 'multiplicity': 1},
                {'corepresentation': '1E3h', 'multiplicity': 1},
                {'corepresentation': '2E3h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E1', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E3h',
            'symmetrized_cube': [{'corepresentation': '2E3h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A2', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E3h',
            'symmetrized_cube': [{'corepresentation': '1E3h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A2', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2C3v#/character_table/irreps',
    'vector_corepresentations': 'magnetic/C6v-C3v#/corepresentations',
    'vector_products': 'magnetic/C6v-C3v#/fusion'
}
