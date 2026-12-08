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
        'symbol': "2S_21'",
        'symmetry_number': 'rotation/S2#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {
                    'components': [{'e': Rational(1,1), 'generator': 1}, {'e': Rational(1,1), 'generator': 3}],
                    'degree': 2
                },
                {
                    'components': [{'generator': 1, 'q': [1, 1]}, {'generator': 3, 'q': [-1, 1]}],
                    'degree': 2,
                    'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                },
                {
                    'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                    'degree': 2
                }
            ],
            'real_form': 'pointless',
            'relation': {
                'degree': 4,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(4,1)},
                    {'exponents': [0, 2, 0], 'value': Rational(1,1)},
                    {'exponents': [2, 0, 0], 'value': Rational(1,1)}
                ]
            },
            'ring': 'double/2S2#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'b',
                    'irrep': 'A1hg',
                    'module': 'double/2S2#/invariants/binary/semi_invariants/0',
                    'pairs': [{'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 1}]
                }
            ]
        },
        'molien': 'double/2S2#/invariants/molien',
        'two_vectors': 'magnetic/S2-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/S2-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2S2-1p.json.gz',
        'levels': [
            {
                'case': 'b',
                'dimension': 2,
                'kramers': True,
                'level': 'A1hg',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [{'corepresentation': 'Ag', 'multiplicity': 3}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 5, 0, 9]},
                    'electric-toroidal': {'count': [0, 3, 0, 7, 0]},
                    'magnetic': {'count': [0, 9, 0, 21, 0]},
                    'magnetic-toroidal': {'count': [3, 0, 15, 0, 27]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 0, 3]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 3, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 9, 0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [3, 0, 9]}
                }
            },
            {
                'case': 'b',
                'dimension': 2,
                'kramers': True,
                'level': 'A1hu',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [{'corepresentation': 'Ag', 'multiplicity': 3}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 5, 0, 9]},
                    'electric-toroidal': {'count': [0, 3, 0, 7, 0]},
                    'magnetic': {'count': [0, 9, 0, 21, 0]},
                    'magnetic-toroidal': {'count': [3, 0, 15, 0, 27]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 0, 3]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 3, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 9, 0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [3, 0, 9]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [{'corepresentation': 'Ag', 'multiplicity': 3}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 5, 0, 9]},
                    'electric-toroidal': {'count': [0, 3, 0, 7, 0]},
                    'magnetic': {'count': [0, 9, 0, 21, 0]},
                    'magnetic-toroidal': {'count': [3, 0, 15, 0, 27]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 0, 3]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 3, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 9, 0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [3, 0, 9]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 6}],
                    'odd': [{'corepresentation': 'Ag', 'multiplicity': 10}]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 10,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [6, 0, 30, 0, 54]},
                    'electric-toroidal': {'count': [0, 18, 0, 42, 0]},
                    'magnetic': {'count': [0, 30, 0, 70, 0]},
                    'magnetic-toroidal': {'count': [10, 0, 50, 0, 90]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [6, 0, 18]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 18, 0, 6]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 30, 0, 10]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [10, 0, 30]}
                }
            }
        ]
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'spin_orbitals': 'double/2S2#/spin_orbitals',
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
    'vector_products': 'magnetic/S2-1p#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 54, '1,3': 0, '2,1': 0, '2,2': 36, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 9, '1,2': 54, '1,3': 30, '2,1': 54, '2,2': 36, '3,1': 30},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 54, '2,2': 36, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 27, '1,2': 0, '1,3': 90, '2,1': 0, '2,2': 36, '3,1': 90},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1hg',
            'series': {
                'axial_even': {'denominator': [1, 1, 1], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 9, 3, 3]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 3]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 0, 3]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 54, '1,3': 0, '2,1': 0, '2,2': 36, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 9, '1,2': 54, '1,3': 30, '2,1': 54, '2,2': 36, '3,1': 30},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 54, '2,2': 36, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 27, '1,2': 0, '1,3': 90, '2,1': 0, '2,2': 36, '3,1': 90},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1hu',
            'series': {
                'axial_even': {'denominator': [1, 1, 1], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 9, 3, 3]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 3]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 0, 3]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 54, '1,3': 0, '2,1': 0, '2,2': 36, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 9, '1,2': 54, '1,3': 30, '2,1': 54, '2,2': 36, '3,1': 30},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 54, '2,2': 36, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 27, '1,2': 0, '1,3': 90, '2,1': 0, '2,2': 36, '3,1': 90},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [1, 1, 1], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 9, 3, 3]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 3]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 0, 3]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 180, '1,3': 0, '2,1': 0, '2,2': 216, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 54, '1,2': 180, '1,3': 180, '2,1': 180, '2,2': 216, '3,1': 180},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 180, '2,2': 216, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 90, '1,2': 0, '1,3': 300, '2,1': 0, '2,2': 216, '3,1': 300},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 1, 1], 'numerator': [6]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [6, 30, 18, 10]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [6, 0, 18]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [6, 0, 18]}
            }
        }
    ]
}
