# 2D1h-C2 (2D_1h(C_2)): data/json/2D1h-C2.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': True,
            'class': 'sh',
            'element_order': 2,
            'inverse_class': 'sh',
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
        'corepresentations': ['A', 'B', '1E1h', '2E1h'],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
            ]
        ],
        'classes': [['E'], ['bE'], ['C2'], ['bC2']],
        'rows': [['1E1h'], ['2E1h']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E1h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E1h'
        }
    ],
    'frame': 'magnetic/D1h-C2#/frame',
    'fusion': {
        'corepresentations': ['A', 'B', '1E1h', '2E1h'],
        'products': [
            {'a': 'A', 'b': '1E1h', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E1h', 'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E1h', 'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]},
            {'a': 'B', 'b': '2E1h', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]},
            {'a': '1E1h', 'b': '1E1h', 'terms': [{'corepresentation': 'B', 'multiplicity': 1}]},
            {'a': '1E1h', 'b': '2E1h', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {'a': '2E1h', 'b': '2E1h', 'terms': [{'corepresentation': 'B', 'multiplicity': 1}]}
        ]
    },
    'group': {
        'G': 'double/2D1h#',
        'H': 'double/2C2#',
        'abstract_type': 'Dih(8)',
        'centralizer': {'normalizer_index': 8, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D1h-C2#',
        'gap_smallgroup_id': [8, 3],
        'hermann_mauguin': "^dm'm'2",
        'magnetic_type': 'III',
        'node': 'n02',
        'normalizer': {'index': 8, 'symbol': "2D_4h1'"},
        'symbol': '2D_1h(C_2)',
        'symmetry_number': 'rotation/D1h#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 4},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 4}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 8,
                'terms': [
                    {'exponents': [0, 1, 1], 'value': Rational(-1,1)},
                    {'exponents': [4, 0, 0], 'value': Rational(1,1)}
                ]
            },
            'ring': 'double/2C2#/invariants/binary',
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
                    'irrep': 'B',
                    'module': 'double/2C2#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 1}],
                            'degree': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 2}],
                            'degree': 3
                        }
                    ],
                    'irrep': '1E1h',
                    'module': 'double/2C2#/invariants/binary/semi_invariants/1'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 1}],
                            'degree': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 2}],
                            'degree': 3
                        }
                    ],
                    'irrep': '2E1h',
                    'module': 'double/2C2#/invariants/binary/semi_invariants/2'
                }
            ]
        },
        'molien': {'irreps': 'double/2C2#/invariants/molien/irreps', 'levels': []},
        'two_vectors': 'magnetic/D1h-C2#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D1h-C2#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D1h-C2.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E1h',
                'operators': {'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 2, 2, 3]},
                    'electric-toroidal': {'count': [0, 0, 1, 1, 2]},
                    'magnetic': {'count': [1, 1, 2, 2, 3]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 1, 2]}
                },
                'series': {
                    'electric': {'denominator': [1, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 2], 'numerator': [0, 0, 1]},
                    'magnetic': {'denominator': [1, 2], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [1, 2], 'numerator': [0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E1h',
                'operators': {'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 2, 2, 3]},
                    'electric-toroidal': {'count': [0, 0, 1, 1, 2]},
                    'magnetic': {'count': [1, 1, 2, 2, 3]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 1, 2]}
                },
                'series': {
                    'electric': {'denominator': [1, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 2], 'numerator': [0, 0, 1]},
                    'magnetic': {'denominator': [1, 2], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [1, 2], 'numerator': [0, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'kramers': False,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1p', 'multiplicity': 2},
                        {'irrep': 'A2p', 'multiplicity': 1},
                        {'irrep': 'A2pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 4,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 4, 6, 8, 10]},
                    'electric-toroidal': {'count': [0, 2, 4, 6, 8]},
                    'magnetic': {'count': [2, 4, 6, 8, 10]},
                    'magnetic-toroidal': {'count': [0, 2, 4, 6, 8]}
                },
                'series': {
                    'electric': {'denominator': [1, 1], 'numerator': [2]},
                    'electric-toroidal': {'denominator': [1, 1], 'numerator': [0, 2]},
                    'magnetic': {'denominator': [1, 1], 'numerator': [2]},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': [0, 2]}
                }
            },
            {
                'dimension': 4,
                'kramers': False,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1p', 'multiplicity': 6},
                        {'irrep': 'A2p', 'multiplicity': 4},
                        {'irrep': 'A1pp', 'multiplicity': 2},
                        {'irrep': 'A2pp', 'multiplicity': 4}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 14,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [6, 14, 22, 30, 38]},
                    'electric-toroidal': {'count': [2, 10, 18, 26, 34]},
                    'magnetic': {'count': [6, 14, 22, 30, 38]},
                    'magnetic-toroidal': {'count': [2, 10, 18, 26, 34]}
                },
                'series': {
                    'electric': {'denominator': [1, 1], 'numerator': [6, 2]},
                    'electric-toroidal': {'denominator': [1, 1], 'numerator': [2, 6]},
                    'magnetic': {'denominator': [1, 1], 'numerator': [6, 2]},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': [2, 6]}
                }
            }
        ]
    },
    'level_operators': [],
    'monomorphism': {'map': [0, 1, 3, 2]},
    'representative': 4,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C2', 'elements': [2, 3], 'sign': 1},
        {'class': 'sh', 'elements': [4, 5], 'sign': -1},
        {'class': 'sv', 'elements': [6, 7], 'sign': -1}
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2D1h#/spin_orbitals',
        'shells': [
            {
                'functions': ['s'],
                'l': 0,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 's', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 's', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 's', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 's', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A1p'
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
                                'corepresentation': '1E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'p_x', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'p_x', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'p_x', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'p_x', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A1p'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'p_y', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'p_y', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'p_y', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'p_y', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A2p'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'p_z', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'p_z', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'p_z', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'p_z', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A2pp'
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
                                'corepresentation': '1E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'd_z2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_z2', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'd_x2-y2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_x2-y2', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'd_z2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_z2', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'd_x2-y2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_x2-y2', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A1p'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'd_xy', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_xy', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'd_xy', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_xy', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A2p'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'd_yz', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_yz', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'd_yz', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_yz', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A1pp'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'd_zx', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_zx', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'd_zx', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_zx', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A2pp'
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
                                'corepresentation': '1E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_xz2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_xz2', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_x(x2-3y2)', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_x(x2-3y2)', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_xz2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_xz2', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_x(x2-3y2)', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_x(x2-3y2)', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A1p'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_yz2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_yz2', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_y(3x2-y2)', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_y(3x2-y2)', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_yz2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_yz2', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_y(3x2-y2)', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_y(3x2-y2)', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A2p'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_xyz', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_xyz', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_xyz', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_xyz', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A1pp'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_z3', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_z3', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_z(x2-y2)', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_z(x2-y2)', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_z3', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_z3', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_z(x2-y2)', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_z(x2-y2)', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A2pp'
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
                    'corepresentation': '1E1h',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}
                            ]
                        }
                    ]
                },
                {
                    'N': Rational(2,1),
                    'copy': 1,
                    'corepresentation': '2E1h',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'E1h',
            'terms': [
                {'corepresentation': '1E1h', 'multiplicity': 1},
                {'corepresentation': '2E1h', 'multiplicity': 1}
            ]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 132,
            'blocks': [
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [-1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [1, 1], 'twoM': -9}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [1, 1], 'twoM': -11}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [-1, 1], 'twoM': -9}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [-1, 1], 'twoM': -11}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [-1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [-1, 1], 'twoM': -11}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [-1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [1, 1], 'twoM': -9}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [1, 1], 'twoM': -11}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [1, 1], 'twoM': -13}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [1, 1], 'twoM': -11}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [1, 1], 'twoM': -15}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [-1, 1], 'twoM': -9}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [-1, 1], 'twoM': -11}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [-1, 1], 'twoM': -13}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [-1, 1], 'twoM': -15}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [-1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [-1, 1], 'twoM': -11}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [-1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [-1, 1], 'twoM': -15}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 9},
                    'kappa': 9,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 17}, {'q': [-1, 1], 'twoM': -17}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [1, 1], 'twoM': -9}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [1, 1], 'twoM': -11}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [1, 1], 'twoM': -13}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [1, 1], 'twoM': -15}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 9},
                    'kappa': 9,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 17}, {'q': [1, 1], 'twoM': -17}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [1, 1], 'twoM': -11}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [1, 1], 'twoM': -15}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 9},
                    'kappa': 9,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 17}, {'q': [1, 1], 'twoM': -17}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 10},
                    'kappa': 10,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 19}, {'q': [1, 1], 'twoM': -19}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [-1, 1], 'twoM': -9}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [-1, 1], 'twoM': -11}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [-1, 1], 'twoM': -13}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [-1, 1], 'twoM': -15}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 9},
                    'kappa': 9,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 17}, {'q': [-1, 1], 'twoM': -17}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 10},
                    'kappa': 10,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 19}, {'q': [-1, 1], 'twoM': -19}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [-1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [-1, 1], 'twoM': -11}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [-1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [-1, 1], 'twoM': -15}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 9},
                    'kappa': 9,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 17}, {'q': [-1, 1], 'twoM': -17}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 10},
                    'kappa': 10,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 19}, {'q': [-1, 1], 'twoM': -19}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 11},
                    'kappa': 11,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 21}, {'q': [-1, 1], 'twoM': -21}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [1, 1], 'twoM': -9}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [1, 1], 'twoM': -11}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [1, 1], 'twoM': -13}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [1, 1], 'twoM': -15}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 9},
                    'kappa': 9,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 17}, {'q': [1, 1], 'twoM': -17}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 10},
                    'kappa': 10,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 19}, {'q': [1, 1], 'twoM': -19}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 11},
                    'kappa': 11,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 21}, {'q': [1, 1], 'twoM': -21}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 1
                        }
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2D1h#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            {'1E1h': 1, '2E1h': 1},
            {'1E1h': 2, '2E1h': 2},
            {'1E1h': 3, '2E1h': 3},
            {'1E1h': 4, '2E1h': 4},
            {'1E1h': 5, '2E1h': 5},
            {'1E1h': 6, '2E1h': 6},
            {'1E1h': 7, '2E1h': 7}
        ],
        'twoJ_max': 13,
        'u': [
            {'1E1h': 1, '2E1h': 1},
            {'1E1h': 2, '2E1h': 2},
            {'1E1h': 3, '2E1h': 3},
            {'1E1h': 4, '2E1h': 4},
            {'1E1h': 5, '2E1h': 5},
            {'1E1h': 6, '2E1h': 6},
            {'1E1h': 7, '2E1h': 7}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D1h-C2#/subgroup_lattice',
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
                'centralizer': 'n05',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n05',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n06',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n06',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n04',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n07',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n01', 'n02'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n07',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n06',
                'class_size': 1,
                'covers': ['n01', 'n03'],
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
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n04', 'n05', 'n06'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n07',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E1h',
            'symmetrized_cube': [{'corepresentation': '2E1h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'B', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E1h',
            'symmetrized_cube': [{'corepresentation': '1E1h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'B', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2C2#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D1h-C2#/corepresentations',
    'vector_products': 'magnetic/D1h-C2#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 9, '2,1': 5, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 9, '2,1': 5, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 7, '2,1': 5, '2,2': 12, '3,1': 7},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 7, '2,1': 3, '2,2': 12, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1h',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 9, '2,1': 5, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 9, '2,1': 5, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 7, '2,1': 5, '2,2': 12, '3,1': 7},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 7, '2,1': 3, '2,2': 12, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E1h',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 10, '1,2': 20, '1,3': 32, '2,1': 20, '2,2': 40, '3,1': 32},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 10, '1,2': 20, '1,3': 32, '2,1': 20, '2,2': 40, '3,1': 32},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 8, '1,2': 16, '1,3': 28, '2,1': 20, '2,2': 40, '3,1': 28},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 8, '1,2': 20, '1,3': 28, '2,1': 16, '2,2': 40, '3,1': 28},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [2, 0, 2]},
                'axial_odd': {'denominator': [1, 1, 2], 'numerator': [2]},
                'polar_even': {'denominator': [1, 1, 2], 'numerator': [2]},
                'polar_odd': {'denominator': [1, 2, 2], 'numerator': [2, 0, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 38, '1,2': 76, '1,3': 124, '2,1': 76, '2,2': 152, '3,1': 124},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 38, '1,2': 76, '1,3': 124, '2,1': 76, '2,2': 152, '3,1': 124},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 34, '1,2': 68, '1,3': 116, '2,1': 76, '2,2': 152, '3,1': 116},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 34, '1,2': 76, '1,3': 116, '2,1': 68, '2,2': 152, '3,1': 116},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [6, 4, 6]},
                'axial_odd': {'denominator': [1, 1, 2], 'numerator': [6, 2]},
                'polar_even': {'denominator': [1, 1, 2], 'numerator': [6, 2]},
                'polar_odd': {'denominator': [1, 2, 2], 'numerator': [6, 4, 6]}
            }
        }
    ]
}
