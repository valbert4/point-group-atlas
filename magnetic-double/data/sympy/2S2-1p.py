# 2S2-1p (2S_21'): data/json/2S2-1p.json as a Python dict of SymPy values.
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
        'corepresentations': ['Ag', 'Au', 'A1hg', 'A1hu'],
        'kind': 'table',
        'products': [
            {
                'a': 'Ag',
                'b': 'A1hg',
                'couplings': [
                    {
                        'c': 'A1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S2#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': 'A1hu',
                'couplings': [
                    {
                        'c': 'A1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S2#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': 'A1hg',
                'couplings': [
                    {
                        'c': 'A1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S2#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': 'A1hu',
                'couplings': [
                    {
                        'c': 'A1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S2#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1hg',
                'b': 'A1hg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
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
                        'c': 'Ag',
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
                        'c': 'Ag',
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
                        'c': 'Ag',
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
                'a': 'A1hg',
                'b': 'A1hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Au',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Au',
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
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Au',
                        'kappa': 3,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Au',
                        'kappa': 4,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'A1hu',
                'b': 'A1hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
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
                        'c': 'Ag',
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
                        'c': 'Ag',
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
                        'c': 'Ag',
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
            }
        ]
    },
    'corepresentation_table': {
        'characters': [
            [Rational(2,1), Rational(-2,1), Rational(2,1), Rational(-2,1)],
            [Rational(2,1), Rational(-2,1), Rational(-2,1), Rational(2,1)]
        ],
        'classes': [['E'], ['bE'], ['i'], ['bi']],
        'rows': [['A1hg', 'A1hg'], ['A1hu', 'A1hu']]
    },
    'corepresentations': [
        {
            'N': 'double/2S2#/clebsch_gordan/products/4/couplings/0',
            'case': 'b',
            'irrep': 'A1hg'
        },
        {
            'N': 'double/2S2#/clebsch_gordan/products/6/couplings/0',
            'case': 'b',
            'irrep': 'A1hu'
        }
    ],
    'fusion': {
        'corepresentations': ['Ag', 'Au', 'A1hg', 'A1hu'],
        'products': [
            {
                'a': 'Ag',
                'b': 'A1hg',
                'terms': [{'corepresentation': 'A1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': 'A1hu',
                'terms': [{'corepresentation': 'A1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': 'A1hg',
                'terms': [{'corepresentation': 'A1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': 'A1hu',
                'terms': [{'corepresentation': 'A1hg', 'multiplicity': 1}]
            },
            {
                'a': 'A1hg',
                'b': 'A1hg',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 4}]
            },
            {
                'a': 'A1hg',
                'b': 'A1hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 4}]
            },
            {
                'a': 'A1hu',
                'b': 'A1hu',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 4}]
            }
        ]
    },
    'group': {
        'G': 'double/2S2#',
        'abstract_type': 'Z_4 x Z_2',
        'centralizer': {'normalizer_index': 1, 'symbol': "Pin^-(3)1'"},
        'cover_of': 'magnetic/S2-1p#',
        'gap_smallgroup_id': [8, 2],
        'hermann_mauguin': "^d-11'",
        'magnetic_type': 'II',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "Pin^-(3)1'"},
        'symbol': "2S_21'"
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'subduction_corepresentations': {
        'g': [
            {'A1hg': 1, 'A1hu': 0},
            {'A1hg': 2, 'A1hu': 0},
            {'A1hg': 3, 'A1hu': 0},
            {'A1hg': 4, 'A1hu': 0},
            {'A1hg': 5, 'A1hu': 0},
            {'A1hg': 6, 'A1hu': 0},
            {'A1hg': 7, 'A1hu': 0}
        ],
        'twoJ_max': 13,
        'u': [
            {'A1hg': 0, 'A1hu': 1},
            {'A1hg': 0, 'A1hu': 2},
            {'A1hg': 0, 'A1hu': 3},
            {'A1hg': 0, 'A1hu': 4},
            {'A1hg': 0, 'A1hu': 5},
            {'A1hg': 0, 'A1hu': 6},
            {'A1hg': 0, 'A1hu': 7}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/S2-1p#/subgroup_lattice',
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
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n07',
                'order': 2,
                'record': 'double/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n07',
                'order': 2,
                'record': 'double/S2b#',
                'symbol': 'S_2b'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n07',
                'order': 4,
                'record': 'double/2S2#',
                'symbol': '2S_2'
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
                'covers': ['n01'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n07',
                'order': 4,
                'record': 'magnetic-double/2S2-C1#',
                'symbol': '2S_2(C_1)'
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
                'record': 'magnetic-double/2S2-1p#',
                'symbol': "2S_21'"
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': 'A1hg',
            'symmetrized_cube': [{'corepresentation': 'A1hg', 'multiplicity': 2}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 3}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': 'A1hu',
            'symmetrized_cube': [{'corepresentation': 'A1hu', 'multiplicity': 2}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 3}]
        }
    ],
    'unitary_irreps': 'double/2S2#/character_table/irreps',
    'vector_corepresentations': 'magnetic/S2-1p#/corepresentations',
    'vector_products': 'magnetic/S2-1p#/fusion'
}
