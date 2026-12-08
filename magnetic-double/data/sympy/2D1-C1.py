# 2D1-C1 (2D_1(C_1)): data/json/2D1-C1.json as a Python dict of SymPy values.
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
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C1#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [[Rational(1,1), Rational(-1,1)]],
        'classes': [['E'], ['bE']],
        'rows': [['A1h']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A1h'
        }
    ],
    'frame': 'magnetic/D1-C1#/frame',
    'fusion': {
        'corepresentations': ['A', 'A1h'],
        'products': [
            {'a': 'A', 'b': 'A1h', 'terms': [{'corepresentation': 'A1h', 'multiplicity': 1}]},
            {'a': 'A1h', 'b': 'A1h', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]}
        ]
    },
    'group': {
        'G': 'double/2D1#',
        'H': 'double/2C1#',
        'abstract_type': 'Z_2 x Z_2',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/D1-C1#',
        'gap_smallgroup_id': [4, 2],
        'hermann_mauguin': "^d2'",
        'magnetic_type': 'III',
        'node': 'n01',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2D_infh1'"},
        'symbol': '2D_1(C_1)',
        'symmetry_number': 'rotation/D1#/group/symmetry_number'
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
            'ring': 'double/2C1#/invariants/binary',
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
                    'irrep': 'A1h',
                    'module': 'double/2C1#/invariants/binary/semi_invariants/0'
                }
            ]
        },
        'molien': {'irreps': 'double/2C1#/invariants/molien/irreps', 'levels': []},
        'two_vectors': 'magnetic/D1-C1#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D1-C1#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D1-C1.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A1h',
                'operators': {'terms': [{'irrep': 'A', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 3, 3, 5]},
                    'electric-toroidal': {'count': [1, 1, 3, 3, 5]},
                    'magnetic': {'count': [0, 2, 2, 4, 4]},
                    'magnetic-toroidal': {'count': [0, 2, 2, 4, 4]}
                },
                'series': {
                    'electric': {'denominator': [1, 2], 'numerator': [1, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 2], 'numerator': [1, 0, 1]},
                    'magnetic': {'denominator': [1, 2], 'numerator': [0, 2]},
                    'magnetic-toroidal': {'denominator': [1, 2], 'numerator': [0, 2]}
                }
            },
            {
                'dimension': 2,
                'kramers': False,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [{'irrep': 'A', 'multiplicity': 3}, {'irrep': 'B', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 4,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [3, 5, 11, 13, 19]},
                    'electric-toroidal': {'count': [3, 5, 11, 13, 19]},
                    'magnetic': {'count': [1, 7, 9, 15, 17]},
                    'magnetic-toroidal': {'count': [1, 7, 9, 15, 17]}
                },
                'series': {
                    'electric': {'denominator': [1, 2], 'numerator': [3, 2, 3]},
                    'electric-toroidal': {'denominator': [1, 2], 'numerator': [3, 2, 3]},
                    'magnetic': {'denominator': [1, 2], 'numerator': [1, 6, 1]},
                    'magnetic-toroidal': {'denominator': [1, 2], 'numerator': [1, 6, 1]}
                }
            },
            {
                'dimension': 4,
                'kramers': False,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [{'irrep': 'A', 'multiplicity': 10}, {'irrep': 'B', 'multiplicity': 6}]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 16,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [10, 22, 42, 54, 74]},
                    'electric-toroidal': {'count': [10, 22, 42, 54, 74]},
                    'magnetic': {'count': [6, 26, 38, 58, 70]},
                    'magnetic-toroidal': {'count': [6, 26, 38, 58, 70]}
                },
                'series': {
                    'electric': {'denominator': [1, 2], 'numerator': [10, 12, 10]},
                    'electric-toroidal': {'denominator': [1, 2], 'numerator': [10, 12, 10]},
                    'magnetic': {'denominator': [1, 2], 'numerator': [6, 20, 6]},
                    'magnetic-toroidal': {'denominator': [1, 2], 'numerator': [6, 20, 6]}
                }
            }
        ]
    },
    'level_operators': [],
    'monomorphism': {'map': [0, 1]},
    'representative': 2,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C2', 'elements': [2], 'sign': -1},
        {'class': 'bC2', 'elements': [3], 'sign': -1}
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2D1#/spin_orbitals',
        'shells': [
            {
                'functions': ['s'],
                'l': 0,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 1},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 1},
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
                        'orbital_id': 'A'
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 1},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 1},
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
                        'orbital_id': 'A'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 1},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 1},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 2},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 2},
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
                        'orbital_id': 'B'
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 1},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 1},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 2},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 2},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 3},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 3},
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
                        'orbital_id': 'A'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 1},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 1},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 2},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 2},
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
                        'orbital_id': 'B'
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 1},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 1},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 2},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 2},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 3},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 3},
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
                        'orbital_id': 'A'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 1},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 1},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 2},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 2},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 3},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 3},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 4},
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
                                'corepresentation': 'A1h',
                                'dim': 1,
                                'from': {'irrep': '1E1h', 'kappa': 4},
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
                        'orbital_id': 'B'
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
                    'corepresentation': 'A1h',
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
                    'corepresentation': 'A1h',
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
            'irrep': '1E1h',
            'terms': [{'corepresentation': 'A1h', 'multiplicity': 2}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 132,
            'blocks': [
                {
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 3},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 3},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 3},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 3},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 4},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 4},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 3},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 3},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 4},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 4},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 5},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 5},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 3},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 3},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 4},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 4},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 5},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 5},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 6},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 6},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 3},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 3},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 4},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 4},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 5},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 5},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 6},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 6},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 7},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 7},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 3},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 3},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 4},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 4},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 5},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 5},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 6},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 6},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 7},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 7},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 8},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 8},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 3},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 3},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 4},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 4},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 5},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 5},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 6},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 6},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 7},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 7},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 8},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 8},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 9},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 9},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 3},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 3},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 4},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 4},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 5},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 5},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 6},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 6},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 7},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 7},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 8},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 8},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 9},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 9},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 10},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 10},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 1},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 2},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 3},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 3},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 4},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 4},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 5},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 5},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 6},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 6},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 7},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 7},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 8},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 8},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 9},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 9},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 10},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 10},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 11},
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
                    'corepresentation': 'A1h',
                    'dim': 1,
                    'from': {'irrep': '1E1h', 'kappa': 11},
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
        'from': 'double/2D1#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [{'A1h': 2}, {'A1h': 4}, {'A1h': 6}, {'A1h': 8}, {'A1h': 10}, {'A1h': 12}, {'A1h': 14}],
        'twoJ_max': 13,
        'u': [{'A1h': 2}, {'A1h': 4}, {'A1h': 6}, {'A1h': 8}, {'A1h': 10}, {'A1h': 12}, {'A1h': 14}]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D1-C1#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n04',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n04',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n04',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n04',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n04',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n04',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n04',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n04',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n04',
                'class_size': 1,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n04',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A1h',
            'symmetrized_cube': [{'corepresentation': 'A1h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2C1#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D1-C1#/corepresentations',
    'vector_products': 'magnetic/D1-C1#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 4, '1,2': 10, '1,3': 14, '2,1': 8, '2,2': 20, '3,1': 14},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 10, '1,3': 16, '2,1': 10, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 10, '1,3': 16, '2,1': 10, '2,2': 20, '3,1': 16},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 8, '1,3': 14, '2,1': 10, '2,2': 20, '3,1': 14},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1h',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [1, 1, 2], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [1, 1, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 17, '1,2': 38, '1,3': 58, '2,1': 34, '2,2': 76, '3,1': 58},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 19, '1,2': 38, '1,3': 62, '2,1': 38, '2,2': 76, '3,1': 62},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 19, '1,2': 38, '1,3': 62, '2,1': 38, '2,2': 76, '3,1': 62},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 17, '1,2': 34, '1,3': 58, '2,1': 38, '2,2': 76, '3,1': 58},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [3, 2, 3]},
                'axial_odd': {'denominator': [1, 1, 2], 'numerator': [3, 1]},
                'polar_even': {'denominator': [1, 2, 2], 'numerator': [3, 2, 3]},
                'polar_odd': {'denominator': [1, 1, 2], 'numerator': [3, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 70, '1,2': 148, '1,3': 236, '2,1': 140, '2,2': 296, '3,1': 236},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 74, '1,2': 148, '1,3': 244, '2,1': 148, '2,2': 296, '3,1': 244},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 74, '1,2': 148, '1,3': 244, '2,1': 148, '2,2': 296, '3,1': 244},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 70, '1,2': 140, '1,3': 236, '2,1': 148, '2,2': 296, '3,1': 236},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [10, 12, 10]},
                'axial_odd': {'denominator': [1, 1, 2], 'numerator': [10, 6]},
                'polar_even': {'denominator': [1, 2, 2], 'numerator': [10, 12, 10]},
                'polar_odd': {'denominator': [1, 1, 2], 'numerator': [10, 6]}
            }
        }
    ]
}
