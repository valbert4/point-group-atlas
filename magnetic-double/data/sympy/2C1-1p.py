# 2C1-1p (2C_11'): data/json/2C1-1p.json as a Python dict of SymPy values.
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
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A', 'A1h'],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': 'A1h',
                'couplings': [
                    {
                        'c': 'A1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C1#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1h',
                'b': 'A1h',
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
            }
        ]
    },
    'corepresentation_table': {
        'characters': [[Rational(2,1), Rational(-2,1)]],
        'classes': [['E'], ['bE']],
        'rows': [['A1h', 'A1h']]
    },
    'corepresentations': [
        {
            'N': 'double/2C1#/clebsch_gordan/products/1/couplings/0',
            'case': 'b',
            'irrep': 'A1h'
        }
    ],
    'fusion': {
        'corepresentations': ['A', 'A1h'],
        'products': [
            {'a': 'A', 'b': 'A1h', 'terms': [{'corepresentation': 'A1h', 'multiplicity': 1}]},
            {'a': 'A1h', 'b': 'A1h', 'terms': [{'corepresentation': 'A', 'multiplicity': 4}]}
        ]
    },
    'group': {
        'G': 'double/2C1#',
        'abstract_type': 'Z_4',
        'centralizer': {'normalizer_index': 1, 'symbol': "Pin^-(3)1'"},
        'cover_of': 'magnetic/C1-1p#',
        'gap_smallgroup_id': [4, 1],
        'hermann_mauguin': "^d11'",
        'magnetic_type': 'II',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "Pin^-(3)1'"},
        'symbol': "2C_11'",
        'symmetry_number': 'rotation/C1#/group/symmetry_number'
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
            'ring': 'double/2C1#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'b',
                    'irrep': 'A1h',
                    'module': 'double/2C1#/invariants/binary/semi_invariants/0',
                    'pairs': [{'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 1}]
                }
            ]
        },
        'molien': 'double/2C1#/invariants/molien',
        'two_vectors': 'magnetic/C1-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/C1-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2C1-1p.json.gz',
        'levels': [
            {
                'case': 'b',
                'dimension': 2,
                'kramers': True,
                'level': 'A1h',
                'operators': {
                    'even': [{'corepresentation': 'A', 'multiplicity': 1}],
                    'odd': [{'corepresentation': 'A', 'multiplicity': 3}]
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
                    'electric': {'count': [1, 3, 5, 7, 9]},
                    'electric-toroidal': {'count': [1, 3, 5, 7, 9]},
                    'magnetic': {'count': [3, 9, 15, 21, 27]},
                    'magnetic-toroidal': {'count': [3, 9, 15, 21, 27]}
                },
                'series': {
                    'electric': {'denominator': [1, 1], 'numerator': [1, 1]},
                    'electric-toroidal': {'denominator': [1, 1], 'numerator': [1, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': [3, 3]},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': [3, 3]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'even': [{'corepresentation': 'A', 'multiplicity': 1}],
                    'odd': [{'corepresentation': 'A', 'multiplicity': 3}]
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
                    'electric': {'count': [1, 3, 5, 7, 9]},
                    'electric-toroidal': {'count': [1, 3, 5, 7, 9]},
                    'magnetic': {'count': [3, 9, 15, 21, 27]},
                    'magnetic-toroidal': {'count': [3, 9, 15, 21, 27]}
                },
                'series': {
                    'electric': {'denominator': [1, 1], 'numerator': [1, 1]},
                    'electric-toroidal': {'denominator': [1, 1], 'numerator': [1, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': [3, 3]},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': [3, 3]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'even': [{'corepresentation': 'A', 'multiplicity': 6}],
                    'odd': [{'corepresentation': 'A', 'multiplicity': 10}]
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
                    'electric': {'count': [6, 18, 30, 42, 54]},
                    'electric-toroidal': {'count': [6, 18, 30, 42, 54]},
                    'magnetic': {'count': [10, 30, 50, 70, 90]},
                    'magnetic-toroidal': {'count': [10, 30, 50, 70, 90]}
                },
                'series': {
                    'electric': {'denominator': [1, 1], 'numerator': [6, 6]},
                    'electric-toroidal': {'denominator': [1, 1], 'numerator': [6, 6]},
                    'magnetic': {'denominator': [1, 1], 'numerator': [10, 10]},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': [10, 10]}
                }
            }
        ]
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'spin_orbitals': 'double/2C1#/spin_orbitals',
    'subduction_corepresentations': {
        'g': [{'A1h': 1}, {'A1h': 2}, {'A1h': 3}, {'A1h': 4}, {'A1h': 5}, {'A1h': 6}, {'A1h': 7}],
        'twoJ_max': 13,
        'u': [{'A1h': 1}, {'A1h': 2}, {'A1h': 3}, {'A1h': 4}, {'A1h': 5}, {'A1h': 6}, {'A1h': 7}]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/C1-1p#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n02',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n02',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n02',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n02',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n02',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n02',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n02',
                'order': 4,
                'record': 'magnetic-double/2C1-1p#',
                'symbol': "2C_11'"
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': 'A1h',
            'symmetrized_cube': [{'corepresentation': 'A1h', 'multiplicity': 2}],
            'symmetrized_square': [{'corepresentation': 'A', 'multiplicity': 3}]
        }
    ],
    'unitary_irreps': 'double/2C1#/character_table/irreps',
    'vector_corepresentations': 'magnetic/C1-1p#/corepresentations',
    'vector_products': 'magnetic/C1-1p#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 27, '1,2': 54, '1,3': 90, '2,1': 18, '2,2': 36, '3,1': 90},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 9, '1,2': 54, '1,3': 30, '2,1': 54, '2,2': 36, '3,1': 30},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 9, '1,2': 54, '1,3': 30, '2,1': 54, '2,2': 36, '3,1': 30},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 27, '1,2': 18, '1,3': 90, '2,1': 54, '2,2': 36, '3,1': 90},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1h',
            'series': {
                'axial_even': {'denominator': [1, 1, 1], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 9, 3, 3]},
                'polar_even': {'denominator': [1, 1, 1], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 9, 3, 3]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 27, '1,2': 54, '1,3': 90, '2,1': 18, '2,2': 36, '3,1': 90},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 9, '1,2': 54, '1,3': 30, '2,1': 54, '2,2': 36, '3,1': 30},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 9, '1,2': 54, '1,3': 30, '2,1': 54, '2,2': 36, '3,1': 30},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 27, '1,2': 18, '1,3': 90, '2,1': 54, '2,2': 36, '3,1': 90},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [1, 1, 1], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 9, 3, 3]},
                'polar_even': {'denominator': [1, 1, 1], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 9, 3, 3]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 90, '1,2': 180, '1,3': 300, '2,1': 108, '2,2': 216, '3,1': 300},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 54, '1,2': 180, '1,3': 180, '2,1': 180, '2,2': 216, '3,1': 180},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 54, '1,2': 180, '1,3': 180, '2,1': 180, '2,2': 216, '3,1': 180},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 90, '1,2': 108, '1,3': 300, '2,1': 180, '2,2': 216, '3,1': 300},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 1, 1], 'numerator': [6]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [6, 30, 18, 10]},
                'polar_even': {'denominator': [1, 1, 1], 'numerator': [6]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [6, 30, 18, 10]}
            }
        }
    ]
}
