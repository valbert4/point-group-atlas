# 2D1d-C1v (2D_1d(C_1v)): data/json/2D1d-C1v.json as a Python dict of SymPy values.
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
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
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
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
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
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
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
    'corepresentations': [{'case': 'c', 'indicator': 0, 'irrep': '1E1h', 'partner': '2E1h'}],
    'frame': 'magnetic/D1d-C1v#/frame',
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
        'G': 'double/2D1d#',
        'H': 'double/2C1v#',
        'abstract_type': 'double/2D1d#/group/abstract_type',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/D1d-C1v#',
        'gap_smallgroup_id': 'double/2D1d#/group/gap_smallgroup_id',
        'hermann_mauguin': "^d2'/m",
        'magnetic_type': 'III',
        'node': 'n06',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2D_infh1'"},
        'symbol': '2D_1d(C_1v)',
        'symmetry_number': 'rotation/D1d#/group/symmetry_number'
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
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 2}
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
        'molien': {
            'irreps': 'double/2C1v#/invariants/molien/irreps',
            'levels': [
                {
                    'case': 'c',
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'hilbert_series': 'double/2C1v#/invariants/molien/levels/0/hilbert_series',
                    'members': ['1E1h', '2E1h']
                }
            ]
        },
        'two_vectors': 'magnetic/D1d-C1v#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D1d-C1v#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D1d-C1v.json.gz',
        'levels': [
            {
                'blocks': ['1E1h', '2E1h'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': '1E1h',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 2},
                        {'irrep': 'Bu', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [0, 2],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 4, 3, 10, 5]},
                    'electric-toroidal': {'count': [2, 1, 8, 3, 14]},
                    'magnetic': {'count': [0, 5, 2, 11, 4]},
                    'magnetic-toroidal': {'count': [1, 2, 7, 4, 13]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 4, 1, 2]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [2, 1, 4, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 5, 2, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [1, 2, 5]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 2},
                        {'irrep': 'Bu', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [0, 2],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 4, 3, 10, 5]},
                    'electric-toroidal': {'count': [2, 1, 8, 3, 14]},
                    'magnetic': {'count': [0, 5, 2, 11, 4]},
                    'magnetic-toroidal': {'count': [1, 2, 7, 4, 13]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 4, 1, 2]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [2, 1, 4, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 5, 2, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [1, 2, 5]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 4},
                        {'irrep': 'Bg', 'multiplicity': 2},
                        {'irrep': 'Au', 'multiplicity': 6},
                        {'irrep': 'Bu', 'multiplicity': 4}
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
                    'electric': {'count': [4, 14, 16, 34, 28]},
                    'electric-toroidal': {'count': [6, 8, 26, 20, 46]},
                    'magnetic': {'count': [2, 16, 14, 36, 26]},
                    'magnetic-toroidal': {'count': [4, 10, 24, 22, 44]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [4, 14, 8, 6]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [6, 8, 14, 4]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [2, 16, 10, 4]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [4, 10, 16, 2]}
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': '1E1h',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'irrep': 'Au', 'multiplicity': 2},
                {'irrep': 'Bu', 'multiplicity': 1}
            ]
        }
    ],
    'monomorphism': {'map': [0, 1, 6, 7]},
    'representative': 2,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C2', 'elements': [2], 'sign': -1},
        {'class': 'bC2', 'elements': [3], 'sign': -1},
        {'class': 'i', 'elements': [4], 'sign': -1},
        {'class': 'bi', 'elements': [5], 'sign': -1},
        {'class': 'sd', 'elements': [6], 'sign': 1},
        {'class': 'bsd', 'elements': [7], 'sign': 1}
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
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 's', 'twoMs': 1},
                                            {'e': Rational(1,1), 'function': 's', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 's', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 's', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                        'mu': 2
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
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'p_x', 'twoMs': 1},
                                            {'e': Rational(-1,1), 'function': 'p_x', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'p_x', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'p_x', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'Au'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'p_y', 'twoMs': 1},
                                            {'e': Rational(1,1), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'p_y', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'p_y', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1hu', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'p_z', 'twoMs': 1},
                                            {'e': Rational(1,1), 'function': 'p_z', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'p_z', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'p_z', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                        'mu': 2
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
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_z2', 'twoMs': 1},
                                            {'e': Rational(1,1), 'function': 'd_z2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'd_z2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_z2', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1hg', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': 1},
                                            {'e': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'd_x2-y2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_x2-y2', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1hg', 'kappa': 3},
                                'kappa': 3,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': Rational(1,1), 'function': 'd_yz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'd_yz', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_yz', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'Ag'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_xy', 'twoMs': 1},
                                            {'e': Rational(-1,1), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'd_xy', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_xy', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1hg', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_zx', 'twoMs': 1},
                                            {'e': Rational(-1,1), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'd_zx', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_zx', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                        'mu': 2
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
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': Rational(-1,1), 'function': 'f_xz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'f_xz2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_xz2', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1hu', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_xyz', 'twoMs': 1},
                                            {'e': Rational(-1,1), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'f_xyz', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_xyz', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1hu', 'kappa': 3},
                                'kappa': 3,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_x(x2-3y2)', 'twoMs': 1},
                                            {'e': Rational(-1,1), 'function': 'f_x(x2-3y2)', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'f_x(x2-3y2)', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_x(x2-3y2)', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'Au'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_z3', 'twoMs': 1},
                                            {'e': Rational(1,1), 'function': 'f_z3', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'f_z3', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_z3', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1hu', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_yz2', 'twoMs': 1},
                                            {'e': Rational(1,1), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'f_yz2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_yz2', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1hu', 'kappa': 3},
                                'kappa': 3,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_z(x2-y2)', 'twoMs': 1},
                                            {'e': Rational(1,1), 'function': 'f_z(x2-y2)', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'f_z(x2-y2)', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_z(x2-y2)', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1hu', 'kappa': 4},
                                'kappa': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_y(3x2-y2)', 'twoMs': 1},
                                            {'e': Rational(1,1), 'function': 'f_y(3x2-y2)', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'f_y(3x2-y2)', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_y(3x2-y2)', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                        'mu': 2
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
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E1hg',
            'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': '1E1hu',
            'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 66,
            'blocks': [
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 1}, {'e': Rational(1,1), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 1}, {'e': Rational(-1,1), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 3}, {'e': Rational(-1,1), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 1}, {'e': Rational(1,1), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 3}, {'e': Rational(1,1), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 5}, {'e': Rational(1,1), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 1}, {'e': Rational(-1,1), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 3}, {'e': Rational(-1,1), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 5}, {'e': Rational(-1,1), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(-1,1), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 1}, {'e': Rational(1,1), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 3}, {'e': Rational(1,1), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 5}, {'e': Rational(1,1), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(1,1), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 9}, {'e': Rational(1,1), 'twoM': -9}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [-1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 1}, {'e': Rational(-1,1), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 3}, {'e': Rational(-1,1), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 5}, {'e': Rational(-1,1), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(-1,1), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 9}, {'e': Rational(-1,1), 'twoM': -9}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 11}, {'e': Rational(-1,1), 'twoM': -11}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [1, 1], 'twoM': -11}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 1}, {'e': Rational(1,1), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 3}, {'e': Rational(1,1), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 5}, {'e': Rational(1,1), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(1,1), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 9}, {'e': Rational(1,1), 'twoM': -9}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [-1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 11}, {'e': Rational(1,1), 'twoM': -11}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [-1, 1], 'twoM': -11}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 13}, {'e': Rational(1,1), 'twoM': -13}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [-1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 1}, {'e': Rational(-1,1), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 3}, {'e': Rational(-1,1), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 5}, {'e': Rational(-1,1), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(-1,1), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 9}, {'e': Rational(-1,1), 'twoM': -9}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 11}, {'e': Rational(-1,1), 'twoM': -11}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [1, 1], 'twoM': -11}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 13}, {'e': Rational(-1,1), 'twoM': -13}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 15}, {'e': Rational(-1,1), 'twoM': -15}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [1, 1], 'twoM': -15}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 1}, {'e': Rational(1,1), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 3}, {'e': Rational(1,1), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 5}, {'e': Rational(1,1), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(1,1), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 9}, {'e': Rational(1,1), 'twoM': -9}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [-1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 11}, {'e': Rational(1,1), 'twoM': -11}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [-1, 1], 'twoM': -11}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 13}, {'e': Rational(1,1), 'twoM': -13}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [-1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 15}, {'e': Rational(1,1), 'twoM': -15}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [-1, 1], 'twoM': -15}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 9},
                    'kappa': 9,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 17}, {'e': Rational(1,1), 'twoM': -17}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 17}, {'q': [-1, 1], 'twoM': -17}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 1}, {'e': Rational(-1,1), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 3}, {'e': Rational(-1,1), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 5}, {'e': Rational(-1,1), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(-1,1), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 9}, {'e': Rational(-1,1), 'twoM': -9}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 11}, {'e': Rational(-1,1), 'twoM': -11}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [1, 1], 'twoM': -11}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 13}, {'e': Rational(-1,1), 'twoM': -13}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 15}, {'e': Rational(-1,1), 'twoM': -15}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [1, 1], 'twoM': -15}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 9},
                    'kappa': 9,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 17}, {'e': Rational(-1,1), 'twoM': -17}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 17}, {'q': [1, 1], 'twoM': -17}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 10},
                    'kappa': 10,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 19}, {'e': Rational(-1,1), 'twoM': -19}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 19}, {'q': [1, 1], 'twoM': -19}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 1}, {'e': Rational(1,1), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 3}, {'e': Rational(1,1), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 5}, {'e': Rational(1,1), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(1,1), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 9}, {'e': Rational(1,1), 'twoM': -9}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [-1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 11}, {'e': Rational(1,1), 'twoM': -11}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [-1, 1], 'twoM': -11}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 13}, {'e': Rational(1,1), 'twoM': -13}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [-1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 15}, {'e': Rational(1,1), 'twoM': -15}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [-1, 1], 'twoM': -15}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 9},
                    'kappa': 9,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 17}, {'e': Rational(1,1), 'twoM': -17}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 17}, {'q': [-1, 1], 'twoM': -17}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 10},
                    'kappa': 10,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 19}, {'e': Rational(1,1), 'twoM': -19}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 19}, {'q': [-1, 1], 'twoM': -19}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 11},
                    'kappa': 11,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 21}, {'e': Rational(1,1), 'twoM': -21}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 21}, {'q': [-1, 1], 'twoM': -21}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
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
        'g': [{'1E1h': 1}, {'1E1h': 2}, {'1E1h': 3}, {'1E1h': 4}, {'1E1h': 5}, {'1E1h': 6}, {'1E1h': 7}],
        'twoJ_max': 13,
        'u': [{'1E1h': 1}, {'1E1h': 2}, {'1E1h': 3}, {'1E1h': 4}, {'1E1h': 5}, {'1E1h': 6}, {'1E1h': 7}]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D1d-C1v#/subgroup_lattice',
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
                'node': 'n01',
                'normal': True,
                'normalizer': 'n07',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n07',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n07',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n07',
                'order': 4,
                'record': 'magnetic-double/2S2-C1#',
                'symbol': '2S_2(C_1)'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n07',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n04', 'n05', 'n06'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n07',
                'order': 8,
                'record': 'magnetic-double/2C2h-C1v#',
                'symbol': '2C_2h(C_1v)'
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
    'vector_corepresentations': 'magnetic/D1d-C1v#/corepresentations',
    'vector_products': 'magnetic/D1d-C1v#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 4, '1,2': 28, '1,3': 14, '2,1': 26, '2,2': 20, '3,1': 14},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 28, '1,3': 16, '2,1': 28, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 14, '1,2': 10, '1,3': 46, '2,1': 28, '2,2': 20, '3,1': 46},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 13, '1,2': 26, '1,3': 44, '2,1': 10, '2,2': 20, '3,1': 44},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1h',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 5, 1, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 4, 1, 2]},
                'polar_odd': {'denominator': [1, 1, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 4, '1,2': 28, '1,3': 14, '2,1': 26, '2,2': 20, '3,1': 14},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 28, '1,3': 16, '2,1': 28, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 14, '1,2': 10, '1,3': 46, '2,1': 28, '2,2': 20, '3,1': 46},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 13, '1,2': 26, '1,3': 44, '2,1': 10, '2,2': 20, '3,1': 44},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 5, 1, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 4, 1, 2]},
                'polar_odd': {'denominator': [1, 1, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 26, '1,2': 92, '1,3': 88, '2,1': 88, '2,2': 112, '3,1': 88},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 28, '1,2': 92, '1,3': 92, '2,1': 92, '2,2': 112, '3,1': 92},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 46, '1,2': 56, '1,3': 152, '2,1': 92, '2,2': 112, '3,1': 152},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 44, '1,2': 88, '1,3': 148, '2,1': 56, '2,2': 112, '3,1': 148},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [4, 4, 4]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [4, 16, 8, 4]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [4, 14, 8, 6]},
                'polar_odd': {'denominator': [1, 1, 2], 'numerator': [4, 2]}
            }
        }
    ]
}
