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
        'symbol': "2C_1v1'",
        'symmetry_number': 'rotation/C1v#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 4},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 4}
            ],
            'real_form': 'non-split',
            'relation': {
                'degree': 8,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(-16,1)},
                    {'exponents': [0, 2, 0], 'value': Rational(-1,1)},
                    {'exponents': [4, 0, 0], 'value': Rational(1,1)}
                ]
            },
            'ring': 'double/2C1v#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 2
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 2
                        }
                    ],
                    'irrep': 'App',
                    'module': 'double/2C1v#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'c',
                    'irrep': '1E1h',
                    'module': 'double/2C1v#/invariants/binary/semi_invariants/1',
                    'partner': '2E1h'
                },
                {
                    'case': 'c',
                    'irrep': '2E1h',
                    'module': 'double/2C1v#/invariants/binary/semi_invariants/2',
                    'partner': '1E1h'
                }
            ]
        },
        'molien': 'double/2C1v#/invariants/molien',
        'two_vectors': 'magnetic/C1v-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/C1v-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2C1v-1p.json.gz',
        'levels': [
            {
                'blocks': ['1E1h', '2E1h'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': '1E1h',
                'operators': {
                    'even': [{'corepresentation': 'Ap', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ap', 'multiplicity': 1},
                        {'corepresentation': 'App', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 2, 3, 4, 5]},
                    'electric-toroidal': {'count': [0, 1, 2, 3, 4]},
                    'magnetic': {'count': [2, 5, 8, 11, 14]},
                    'magnetic-toroidal': {'count': [1, 4, 7, 10, 13]}
                },
                'series': {
                    'electric': {'denominator': [1, 1], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 1], 'numerator': [0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': [2, 1]},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': [1, 2]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'even': [{'corepresentation': 'Ap', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ap', 'multiplicity': 1},
                        {'corepresentation': 'App', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 2, 3, 4, 5]},
                    'electric-toroidal': {'count': [0, 1, 2, 3, 4]},
                    'magnetic': {'count': [2, 5, 8, 11, 14]},
                    'magnetic-toroidal': {'count': [1, 4, 7, 10, 13]}
                },
                'series': {
                    'electric': {'denominator': [1, 1], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 1], 'numerator': [0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': [2, 1]},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': [1, 2]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ap', 'multiplicity': 4},
                        {'corepresentation': 'App', 'multiplicity': 2}
                    ],
                    'odd': [
                        {'corepresentation': 'Ap', 'multiplicity': 4},
                        {'corepresentation': 'App', 'multiplicity': 6}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 10,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [4, 10, 16, 22, 28]},
                    'electric-toroidal': {'count': [2, 8, 14, 20, 26]},
                    'magnetic': {'count': [6, 16, 26, 36, 46]},
                    'magnetic-toroidal': {'count': [4, 14, 24, 34, 44]}
                },
                'series': {
                    'electric': {'denominator': [1, 1], 'numerator': [4, 2]},
                    'electric-toroidal': {'denominator': [1, 1], 'numerator': [2, 4]},
                    'magnetic': {'denominator': [1, 1], 'numerator': [6, 4]},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': [4, 6]}
                }
            }
        ]
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'spin_orbitals': 'double/2C1v#/spin_orbitals',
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
    'vector_products': 'magnetic/C1v-1p#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 14, '1,2': 28, '1,3': 46, '2,1': 10, '2,2': 20, '3,1': 46},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 28, '1,3': 16, '2,1': 28, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 26, '1,3': 14, '2,1': 28, '2,2': 20, '3,1': 14},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 13, '1,2': 10, '1,3': 44, '2,1': 26, '2,2': 20, '3,1': 44},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1h',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 5, 1, 1]},
                'polar_even': {'denominator': [1, 1, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 4, 1, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 14, '1,2': 28, '1,3': 46, '2,1': 10, '2,2': 20, '3,1': 46},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 28, '1,3': 16, '2,1': 28, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 26, '1,3': 14, '2,1': 28, '2,2': 20, '3,1': 14},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 13, '1,2': 10, '1,3': 44, '2,1': 26, '2,2': 20, '3,1': 44},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 5, 1, 1]},
                'polar_even': {'denominator': [1, 1, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 4, 1, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 46, '1,2': 92, '1,3': 152, '2,1': 56, '2,2': 112, '3,1': 152},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 28, '1,2': 92, '1,3': 92, '2,1': 92, '2,2': 112, '3,1': 92},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 26, '1,2': 88, '1,3': 88, '2,1': 92, '2,2': 112, '3,1': 88},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 44, '1,2': 56, '1,3': 148, '2,1': 88, '2,2': 112, '3,1': 148},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [4, 4, 4]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [4, 16, 8, 4]},
                'polar_even': {'denominator': [1, 1, 2], 'numerator': [4, 2]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [4, 14, 8, 6]}
            }
        }
    ]
}
