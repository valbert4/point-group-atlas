# 2D1d-S2 (2D_1d(S_2)): data/json/2D1d-S2.json as a Python dict of SymPy values.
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
            'ambivalent': True,
            'class': 'sd',
            'element_order': 2,
            'inverse_class': 'sd',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'bsd',
            'element_order': 2,
            'inverse_class': 'bsd',
            'power_map': 'E'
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
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S2#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1hg',
                'b': 'A1hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S2#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1hu',
                'b': 'A1hu',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S2#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [
            [Rational(1,1), Rational(-1,1), Rational(1,1), Rational(-1,1)],
            [Rational(1,1), Rational(-1,1), Rational(-1,1), Rational(1,1)]
        ],
        'classes': [['E'], ['bE'], ['i'], ['bi']],
        'rows': [['A1hg'], ['A1hu']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A1hg'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A1hu'
        }
    ],
    'frame': 'magnetic/D1d-S2#/frame',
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
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': 'A1hg',
                'b': 'A1hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': 'A1hu',
                'b': 'A1hu',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'double/2D1d#',
        'H': 'double/2S2#',
        'abstract_type': 'Z_2 x Z_2 x Z_2',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/D1d-S2#',
        'gap_smallgroup_id': [8, 5],
        'hermann_mauguin': "^d2'/m'",
        'magnetic_type': 'III',
        'node': 'n05',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2D_infh1'"},
        'symbol': '2D_1d(S_2)',
        'symmetry_number': 'rotation/D1d#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {
                    'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                    'degree': 2
                },
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 2},
                {
                    'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 3}],
                    'degree': 2
                }
            ],
            'real_form': 'split',
            'relation': {
                'degree': 4,
                'terms': [
                    {'exponents': [0, 2, 0], 'value': Rational(1,1)},
                    {'exponents': [1, 0, 1], 'value': Rational(1,1)}
                ]
            },
            'ring': 'double/2S2#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 1}],
                            'degree': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 2}],
                            'degree': 1
                        }
                    ],
                    'irrep': 'A1hg',
                    'module': 'double/2S2#/invariants/binary/semi_invariants/0'
                }
            ]
        },
        'molien': {'irreps': 'double/2S2#/invariants/molien/irreps', 'levels': []},
        'two_vectors': 'magnetic/D1d-S2#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D1d-S2#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D1d-S2.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A1hg',
                'operators': {'terms': [{'irrep': 'Ag', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 3, 0, 5]},
                    'electric-toroidal': {'count': [0, 1, 0, 3, 0]},
                    'magnetic': {'count': [0, 2, 0, 4, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 2, 0, 4]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 2]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 2]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A1hu',
                'operators': {'terms': [{'irrep': 'Ag', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 3, 0, 5]},
                    'electric-toroidal': {'count': [0, 1, 0, 3, 0]},
                    'magnetic': {'count': [0, 2, 0, 4, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 2, 0, 4]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 2]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 2]}
                }
            },
            {
                'dimension': 2,
                'kramers': False,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [{'irrep': 'Ag', 'multiplicity': 3}, {'irrep': 'Bg', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 4,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [3, 0, 11, 0, 19]},
                    'electric-toroidal': {'count': [0, 5, 0, 13, 0]},
                    'magnetic': {'count': [0, 7, 0, 15, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 9, 0, 17]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [3, 0, 5]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 5, 0, 3]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 7, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [1, 0, 7]}
                }
            },
            {
                'dimension': 4,
                'kramers': False,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [{'irrep': 'Ag', 'multiplicity': 10}, {'irrep': 'Bg', 'multiplicity': 6}]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 16,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [10, 0, 42, 0, 74]},
                    'electric-toroidal': {'count': [0, 22, 0, 54, 0]},
                    'magnetic': {'count': [0, 26, 0, 58, 0]},
                    'magnetic-toroidal': {'count': [6, 0, 38, 0, 70]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [10, 0, 22]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 22, 0, 10]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 26, 0, 6]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [6, 0, 26]}
                }
            }
        ]
    },
    'level_operators': [],
    'monomorphism': {'map': [0, 1, 4, 5]},
    'representative': 2,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C2', 'elements': [2], 'sign': -1},
        {'class': 'bC2', 'elements': [3], 'sign': -1},
        {'class': 'i', 'elements': [4], 'sign': 1},
        {'class': 'bi', 'elements': [5], 'sign': 1},
        {'class': 'sd', 'elements': [6], 'sign': -1},
        {'class': 'bsd', 'elements': [7], 'sign': -1}
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2D1d#/spin_orbitals',
        'shells': [
            {
                'functions': ['s'],
                'l': 0,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': 'A1hg',
                                'dim': 1,
                                'from': {'irrep': '1E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 's', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 's', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hg',
                                'dim': 1,
                                'from': {'irrep': '1E1hg', 'kappa': 1},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 's', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'function': 's', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'Ag'
                    }
                ],
                'shell': 's'
            },
            {
                'functions': ['p_x', 'p_y', 'p_z'],
                'l': 1,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_x', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_x', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'Au'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_y', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_y', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 2},
                                'kappa': 3,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_z', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_z', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 2},
                                'kappa': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_z', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_z', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'Bu'
                    }
                ],
                'shell': 'p'
            },
            {
                'functions': ['d_z2', 'd_x2-y2', 'd_xy', 'd_yz', 'd_zx'],
                'l': 2,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': 'A1hg',
                                'dim': 1,
                                'from': {'irrep': '1E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_z2', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_z2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hg',
                                'dim': 1,
                                'from': {'irrep': '1E1hg', 'kappa': 1},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_z2', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_z2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hg',
                                'dim': 1,
                                'from': {'irrep': '1E1hg', 'kappa': 2},
                                'kappa': 3,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hg',
                                'dim': 1,
                                'from': {'irrep': '1E1hg', 'kappa': 2},
                                'kappa': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hg',
                                'dim': 1,
                                'from': {'irrep': '1E1hg', 'kappa': 3},
                                'kappa': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_yz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hg',
                                'dim': 1,
                                'from': {'irrep': '1E1hg', 'kappa': 3},
                                'kappa': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_yz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'Ag'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'A1hg',
                                'dim': 1,
                                'from': {'irrep': '1E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_xy', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hg',
                                'dim': 1,
                                'from': {'irrep': '1E1hg', 'kappa': 1},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_xy', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hg',
                                'dim': 1,
                                'from': {'irrep': '1E1hg', 'kappa': 2},
                                'kappa': 3,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_zx', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hg',
                                'dim': 1,
                                'from': {'irrep': '1E1hg', 'kappa': 2},
                                'kappa': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_zx', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'Bg'
                    }
                ],
                'shell': 'd'
            },
            {
                'functions': ['f_z3', 'f_xz2', 'f_yz2', 'f_z(x2-y2)', 'f_xyz', 'f_x(x2-3y2)', 'f_y(3x2-y2)'],
                'l': 3,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 2},
                                'kappa': 3,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xyz', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 2},
                                'kappa': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xyz', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 3},
                                'kappa': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 3},
                                'kappa': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'Au'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_z3', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_z3', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_z3', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_z3', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 2},
                                'kappa': 3,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_yz2', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 2},
                                'kappa': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_yz2', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 3},
                                'kappa': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 3},
                                'kappa': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 4},
                                'kappa': 7,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1hu',
                                'dim': 1,
                                'from': {'irrep': '1E1hu', 'kappa': 4},
                                'kappa': 8,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'Bu'
                    }
                ],
                'shell': 'f'
            }
        ]
    },
    'splitting': [
        {
            'blocks': [
                {
                    'N': Rational(2,1),
                    'copy': 1,
                    'corepresentation': 'A1hg',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {'e': Rational(1,1), 'i': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                            ]
                        }
                    ]
                },
                {
                    'N': Rational(2,1),
                    'copy': 2,
                    'corepresentation': 'A1hg',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1},
                                {'e': Rational(1,1), 'i': 2}
                            ]
                        }
                    ]
                }
            ],
            'irrep': '1E1hg',
            'terms': [{'corepresentation': 'A1hg', 'multiplicity': 2}]
        },
        {
            'blocks': [
                {
                    'N': Rational(2,1),
                    'copy': 1,
                    'corepresentation': 'A1hu',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {'e': Rational(1,1), 'i': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                            ]
                        }
                    ]
                },
                {
                    'N': Rational(2,1),
                    'copy': 2,
                    'corepresentation': 'A1hu',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1},
                                {'e': Rational(1,1), 'i': 2}
                            ]
                        }
                    ]
                }
            ],
            'irrep': '1E1hu',
            'terms': [{'corepresentation': 'A1hu', 'multiplicity': 2}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 132,
            'blocks': [
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 5,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 6,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 5,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 6,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 7,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 8,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 5,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 6,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 7,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 8,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 9,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 10,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 5,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 6,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 7,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 8,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 9,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 10,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 6},
                    'kappa': 11,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 6},
                    'kappa': 12,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 5,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 6,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 7,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 8,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 9,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 10,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 6},
                    'kappa': 11,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 6},
                    'kappa': 12,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 7},
                    'kappa': 13,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 7},
                    'kappa': 14,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 5,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 6,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 7,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 8,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 9,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 10,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 6},
                    'kappa': 11,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 6},
                    'kappa': 12,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 7},
                    'kappa': 13,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 7},
                    'kappa': 14,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 8},
                    'kappa': 15,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 8},
                    'kappa': 16,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 5,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 6,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 7,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 8,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 9,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 10,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 6},
                    'kappa': 11,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 6},
                    'kappa': 12,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 7},
                    'kappa': 13,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 7},
                    'kappa': 14,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 8},
                    'kappa': 15,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 8},
                    'kappa': 16,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 9},
                    'kappa': 17,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 9},
                    'kappa': 18,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 5,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 6,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 7,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 8,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 9,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 10,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 6},
                    'kappa': 11,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 6},
                    'kappa': 12,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 7},
                    'kappa': 13,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 7},
                    'kappa': 14,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 8},
                    'kappa': 15,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 8},
                    'kappa': 16,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 9},
                    'kappa': 17,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 9},
                    'kappa': 18,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 10},
                    'kappa': 19,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 19},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -19}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 10},
                    'kappa': 20,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 19},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -19}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 5,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 6,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 7,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 8,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 9,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 10,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 6},
                    'kappa': 11,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 6},
                    'kappa': 12,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 7},
                    'kappa': 13,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 7},
                    'kappa': 14,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 8},
                    'kappa': 15,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 8},
                    'kappa': 16,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 9},
                    'kappa': 17,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 9},
                    'kappa': 18,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 10},
                    'kappa': 19,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 19},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -19}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 10},
                    'kappa': 20,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 19},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -19}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 11},
                    'kappa': 21,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 21},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -21}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A1hg',
                    'dim': 1,
                    'from': {'irrep': '1E1hg', 'kappa': 11},
                    'kappa': 22,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 21},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -21}
                            ],
                            'mu': 1
                        }
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2D1d#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            {'A1hg': 2, 'A1hu': 0},
            {'A1hg': 4, 'A1hu': 0},
            {'A1hg': 6, 'A1hu': 0},
            {'A1hg': 8, 'A1hu': 0},
            {'A1hg': 10, 'A1hu': 0},
            {'A1hg': 12, 'A1hu': 0},
            {'A1hg': 14, 'A1hu': 0}
        ],
        'twoJ_max': 13,
        'u': [
            {'A1hg': 0, 'A1hu': 2},
            {'A1hg': 0, 'A1hu': 4},
            {'A1hg': 0, 'A1hu': 6},
            {'A1hg': 0, 'A1hu': 8},
            {'A1hg': 0, 'A1hu': 10},
            {'A1hg': 0, 'A1hu': 12},
            {'A1hg': 0, 'A1hu': 14}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D1d-S2#/subgroup_lattice',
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
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'double/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n05',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'double/S2b#',
                'symbol': 'S_2b'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n06',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n07',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n08',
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
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01', 'n04', 'n05'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'double/2S2#',
                'symbol': '2S_2'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01', 'n06', 'n07'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n02', 'n04', 'n06'],
                'id': 'n11',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n02', 'n05', 'n07'],
                'id': 'n12',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n03', 'n04', 'n07'],
                'id': 'n13',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n03', 'n05', 'n06'],
                'id': 'n14',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n08', 'n09', 'n10', 'n11', 'n12', 'n13', 'n14'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A1hg',
            'symmetrized_cube': [{'corepresentation': 'A1hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A1hu',
            'symmetrized_cube': [{'corepresentation': 'A1hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2S2#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D1d-S2#/corepresentations',
    'vector_products': 'magnetic/D1d-S2#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 10, '1,3': 0, '2,1': 0, '2,2': 20, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 10, '1,3': 16, '2,1': 10, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 10, '2,2': 20, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 0, '1,3': 14, '2,1': 0, '2,2': 20, '3,1': 14},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1hg',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [1, 1, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 10, '1,3': 0, '2,1': 0, '2,2': 20, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 10, '1,3': 16, '2,1': 10, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 10, '2,2': 20, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 0, '1,3': 14, '2,1': 0, '2,2': 20, '3,1': 14},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1hu',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [1, 1, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 38, '1,3': 0, '2,1': 0, '2,2': 76, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 19, '1,2': 38, '1,3': 62, '2,1': 38, '2,2': 76, '3,1': 62},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 38, '2,2': 76, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 17, '1,2': 0, '1,3': 58, '2,1': 0, '2,2': 76, '3,1': 58},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [3, 2, 3]},
                'axial_odd': {'denominator': [1, 1, 2], 'numerator': [3, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [3, 0, 5]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [3, 0, 5]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 148, '1,3': 0, '2,1': 0, '2,2': 296, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 74, '1,2': 148, '1,3': 244, '2,1': 148, '2,2': 296, '3,1': 244},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 148, '2,2': 296, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 70, '1,2': 0, '1,3': 236, '2,1': 0, '2,2': 296, '3,1': 236},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [10, 12, 10]},
                'axial_odd': {'denominator': [1, 1, 2], 'numerator': [10, 6]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [10, 0, 22]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [10, 0, 22]}
            }
        }
    ]
}
