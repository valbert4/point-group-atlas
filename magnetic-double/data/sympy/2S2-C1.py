# 2S2-C1 (2S_2(C_1)): data/json/2S2-C1.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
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
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'b',
            'indicator': -1,
            'irrep': 'A1h'
        }
    ],
    'frame': 'magnetic/S2-C1#/frame',
    'fusion': {
        'corepresentations': ['A', 'A1h'],
        'products': [
            {'a': 'A', 'b': 'A1h', 'terms': [{'corepresentation': 'A1h', 'multiplicity': 1}]},
            {'a': 'A1h', 'b': 'A1h', 'terms': [{'corepresentation': 'A', 'multiplicity': 4}]}
        ]
    },
    'group': {
        'G': 'double/2S2#',
        'H': 'double/2C1#',
        'abstract_type': 'Z_4',
        'centralizer': {'normalizer_index': 1, 'symbol': "Pin^-(3)1'"},
        'cover_of': 'magnetic/S2-C1#',
        'gap_smallgroup_id': [4, 1],
        'hermann_mauguin': "^d-1'",
        'magnetic_type': 'III',
        'node': 'n01',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "Pin^-(3)1'"},
        'symbol': '2S_2(C_1)',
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
        'molien': {
            'irreps': 'double/2C1#/invariants/molien/irreps',
            'levels': [
                {
                    'case': 'b',
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'hilbert_series': 'double/2C1#/invariants/molien/levels/0/hilbert_series',
                    'members': ['A1h', 'A1h']
                }
            ]
        },
        'two_vectors': 'magnetic/S2-C1#/invariants/two_vectors',
        'vector_pairs': 'magnetic/S2-C1#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2S2-C1.json.gz',
        'levels': [
            {
                'case': 'b',
                'dimension': 2,
                'kramers': True,
                'level': 'A1h',
                'operators': {
                    'terms': [{'irrep': 'Ag', 'multiplicity': 1}, {'irrep': 'Au', 'multiplicity': 3}]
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
                    'electric': {'count': [1, 9, 5, 21, 9]},
                    'electric-toroidal': {'count': [3, 3, 15, 7, 27]},
                    'magnetic': {'count': [1, 9, 5, 21, 9]},
                    'magnetic-toroidal': {'count': [3, 3, 15, 7, 27]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 9, 3, 3]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [3, 3, 9, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [1, 9, 3, 3]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [3, 3, 9, 1]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [{'irrep': 'Ag', 'multiplicity': 1}, {'irrep': 'Au', 'multiplicity': 3}]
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
                    'electric': {'count': [1, 9, 5, 21, 9]},
                    'electric-toroidal': {'count': [3, 3, 15, 7, 27]},
                    'magnetic': {'count': [1, 9, 5, 21, 9]},
                    'magnetic-toroidal': {'count': [3, 3, 15, 7, 27]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 9, 3, 3]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [3, 3, 9, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [1, 9, 3, 3]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [3, 3, 9, 1]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [{'irrep': 'Ag', 'multiplicity': 6}, {'irrep': 'Au', 'multiplicity': 10}]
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
                    'electric': {'count': [6, 30, 30, 70, 54]},
                    'electric-toroidal': {'count': [10, 18, 50, 42, 90]},
                    'magnetic': {'count': [6, 30, 30, 70, 54]},
                    'magnetic-toroidal': {'count': [10, 18, 50, 42, 90]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [6, 30, 18, 10]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [10, 18, 30, 6]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [6, 30, 18, 10]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [10, 18, 30, 6]}
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': 'A1h',
            'terms': [{'irrep': 'Ag', 'multiplicity': 1}, {'irrep': 'Au', 'multiplicity': 3}]
        }
    ],
    'monomorphism': {'map': [0, 1]},
    'representative': 2,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'i', 'elements': [2], 'sign': -1},
        {'class': 'bi', 'elements': [3], 'sign': -1}
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2S2#/spin_orbitals',
        'shells': [
            {
                'functions': ['s'],
                'l': 0,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': 'A1h',
                                'dim': 2,
                                'from': {'irrep': 'A1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 's', 'twoMs': 1}], 'mu': 1},
                                    {'components': [{'e': Rational(-1,1), 'function': 's', 'twoMs': -1}], 'mu': 2}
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
                                'corepresentation': 'A1h',
                                'dim': 2,
                                'from': {'irrep': 'A1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'p_x', 'twoMs': 1}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'function': 'p_x', 'twoMs': -1}], 'mu': 2}
                                ]
                            },
                            {
                                'corepresentation': 'A1h',
                                'dim': 2,
                                'from': {'irrep': 'A1hu', 'kappa': 3},
                                'kappa': 2,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'p_y', 'twoMs': 1}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'function': 'p_y', 'twoMs': -1}], 'mu': 2}
                                ]
                            },
                            {
                                'corepresentation': 'A1h',
                                'dim': 2,
                                'from': {'irrep': 'A1hu', 'kappa': 5},
                                'kappa': 3,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'p_z', 'twoMs': 1}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'function': 'p_z', 'twoMs': -1}], 'mu': 2}
                                ]
                            }
                        ],
                        'orbital_id': 'Au'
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
                                'dim': 2,
                                'from': {'irrep': 'A1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'd_z2', 'twoMs': 1}], 'mu': 1},
                                    {'components': [{'e': Rational(-1,1), 'function': 'd_z2', 'twoMs': -1}], 'mu': 2}
                                ]
                            },
                            {
                                'corepresentation': 'A1h',
                                'dim': 2,
                                'from': {'irrep': 'A1hg', 'kappa': 3},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [{'e': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': 1}],
                                        'mu': 1
                                    },
                                    {
                                        'components': [{'e': Rational(-1,1), 'function': 'd_x2-y2', 'twoMs': -1}],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1h',
                                'dim': 2,
                                'from': {'irrep': 'A1hg', 'kappa': 5},
                                'kappa': 3,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'd_xy', 'twoMs': 1}], 'mu': 1},
                                    {'components': [{'e': Rational(-1,1), 'function': 'd_xy', 'twoMs': -1}], 'mu': 2}
                                ]
                            },
                            {
                                'corepresentation': 'A1h',
                                'dim': 2,
                                'from': {'irrep': 'A1hg', 'kappa': 7},
                                'kappa': 4,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'd_yz', 'twoMs': 1}], 'mu': 1},
                                    {'components': [{'e': Rational(-1,1), 'function': 'd_yz', 'twoMs': -1}], 'mu': 2}
                                ]
                            },
                            {
                                'corepresentation': 'A1h',
                                'dim': 2,
                                'from': {'irrep': 'A1hg', 'kappa': 9},
                                'kappa': 5,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'd_zx', 'twoMs': 1}], 'mu': 1},
                                    {'components': [{'e': Rational(-1,1), 'function': 'd_zx', 'twoMs': -1}], 'mu': 2}
                                ]
                            }
                        ],
                        'orbital_id': 'Ag'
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
                                'dim': 2,
                                'from': {'irrep': 'A1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'f_z3', 'twoMs': 1}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'function': 'f_z3', 'twoMs': -1}], 'mu': 2}
                                ]
                            },
                            {
                                'corepresentation': 'A1h',
                                'dim': 2,
                                'from': {'irrep': 'A1hu', 'kappa': 3},
                                'kappa': 2,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'f_xz2', 'twoMs': 1}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'function': 'f_xz2', 'twoMs': -1}], 'mu': 2}
                                ]
                            },
                            {
                                'corepresentation': 'A1h',
                                'dim': 2,
                                'from': {'irrep': 'A1hu', 'kappa': 5},
                                'kappa': 3,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'f_yz2', 'twoMs': 1}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'function': 'f_yz2', 'twoMs': -1}], 'mu': 2}
                                ]
                            },
                            {
                                'corepresentation': 'A1h',
                                'dim': 2,
                                'from': {'irrep': 'A1hu', 'kappa': 7},
                                'kappa': 4,
                                'vectors': [
                                    {
                                        'components': [{'e': Rational(1,1), 'function': 'f_z(x2-y2)', 'twoMs': 1}],
                                        'mu': 1
                                    },
                                    {
                                        'components': [{'e': Rational(1,1), 'function': 'f_z(x2-y2)', 'twoMs': -1}],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1h',
                                'dim': 2,
                                'from': {'irrep': 'A1hu', 'kappa': 9},
                                'kappa': 5,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'f_xyz', 'twoMs': 1}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'function': 'f_xyz', 'twoMs': -1}], 'mu': 2}
                                ]
                            },
                            {
                                'corepresentation': 'A1h',
                                'dim': 2,
                                'from': {'irrep': 'A1hu', 'kappa': 11},
                                'kappa': 6,
                                'vectors': [
                                    {
                                        'components': [{'e': Rational(1,1), 'function': 'f_x(x2-3y2)', 'twoMs': 1}],
                                        'mu': 1
                                    },
                                    {
                                        'components': [{'e': Rational(1,1), 'function': 'f_x(x2-3y2)', 'twoMs': -1}],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A1h',
                                'dim': 2,
                                'from': {'irrep': 'A1hu', 'kappa': 13},
                                'kappa': 7,
                                'vectors': [
                                    {
                                        'components': [{'e': Rational(1,1), 'function': 'f_y(3x2-y2)', 'twoMs': 1}],
                                        'mu': 1
                                    },
                                    {
                                        'components': [{'e': Rational(1,1), 'function': 'f_y(3x2-y2)', 'twoMs': -1}],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'Au'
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
                    'corepresentation': 'A1h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'A1hg',
            'terms': [{'corepresentation': 'A1h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A1h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'A1hu',
            'terms': [{'corepresentation': 'A1h', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 66,
            'blocks': [
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 3},
                    'kappa': 2,
                    'twoJ': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 3},
                    'kappa': 2,
                    'twoJ': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 5},
                    'kappa': 3,
                    'twoJ': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 3},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 5},
                    'kappa': 3,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 7},
                    'kappa': 4,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -7}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 3},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 5},
                    'kappa': 3,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 7},
                    'kappa': 4,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 9},
                    'kappa': 5,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -9}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 3},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 5},
                    'kappa': 3,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 7},
                    'kappa': 4,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -7}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 9},
                    'kappa': 5,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 11},
                    'kappa': 6,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -11}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 3},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 5},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 7},
                    'kappa': 4,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 9},
                    'kappa': 5,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -9}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 11},
                    'kappa': 6,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 13},
                    'kappa': 7,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -13}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 3},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 5},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 7},
                    'kappa': 4,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -7}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 9},
                    'kappa': 5,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 11},
                    'kappa': 6,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -11}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 13},
                    'kappa': 7,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 15},
                    'kappa': 8,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 15}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -15}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 3},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 5},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 7},
                    'kappa': 4,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 9},
                    'kappa': 5,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -9}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 11},
                    'kappa': 6,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 13},
                    'kappa': 7,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -13}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 15},
                    'kappa': 8,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 15}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 17},
                    'kappa': 9,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -17}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 3},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 5},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 7},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -7}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 9},
                    'kappa': 5,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 11},
                    'kappa': 6,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -11}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 13},
                    'kappa': 7,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 15},
                    'kappa': 8,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 15}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -15}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 17},
                    'kappa': 9,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -17}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 19},
                    'kappa': 10,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 19}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -19}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 3},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 5},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 7},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 9},
                    'kappa': 5,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -9}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 11},
                    'kappa': 6,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 13},
                    'kappa': 7,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -13}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 15},
                    'kappa': 8,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 15}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 17},
                    'kappa': 9,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -17}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 19},
                    'kappa': 10,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 19}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -19}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A1h',
                    'dim': 2,
                    'from': {'irrep': 'A1hg', 'kappa': 21},
                    'kappa': 11,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 21}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -21}], 'mu': 2}
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2S2#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [{'A1h': 1}, {'A1h': 2}, {'A1h': 3}, {'A1h': 4}, {'A1h': 5}, {'A1h': 6}, {'A1h': 7}],
        'twoJ_max': 13,
        'u': [{'A1h': 1}, {'A1h': 2}, {'A1h': 3}, {'A1h': 4}, {'A1h': 5}, {'A1h': 6}, {'A1h': 7}]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/S2-C1#/subgroup_lattice',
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
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n02',
                'order': 4,
                'record': 'magnetic-double/2S2-C1#',
                'symbol': '2S_2(C_1)'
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
    'vector_corepresentations': 'magnetic/S2-C1#/corepresentations',
    'vector_products': 'magnetic/S2-C1#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 9, '1,2': 54, '1,3': 30, '2,1': 54, '2,2': 36, '3,1': 30},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 9, '1,2': 54, '1,3': 30, '2,1': 54, '2,2': 36, '3,1': 30},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 27, '1,2': 18, '1,3': 90, '2,1': 54, '2,2': 36, '3,1': 90},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 27, '1,2': 54, '1,3': 90, '2,1': 18, '2,2': 36, '3,1': 90},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1h',
            'series': {
                'axial_even': {'denominator': [1, 1, 1], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 9, 3, 3]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 9, 3, 3]},
                'polar_odd': {'denominator': [1, 1, 1], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 9, '1,2': 54, '1,3': 30, '2,1': 54, '2,2': 36, '3,1': 30},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 9, '1,2': 54, '1,3': 30, '2,1': 54, '2,2': 36, '3,1': 30},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 27, '1,2': 18, '1,3': 90, '2,1': 54, '2,2': 36, '3,1': 90},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 27, '1,2': 54, '1,3': 90, '2,1': 18, '2,2': 36, '3,1': 90},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [1, 1, 1], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 9, 3, 3]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 9, 3, 3]},
                'polar_odd': {'denominator': [1, 1, 1], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 54, '1,2': 180, '1,3': 180, '2,1': 180, '2,2': 216, '3,1': 180},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 54, '1,2': 180, '1,3': 180, '2,1': 180, '2,2': 216, '3,1': 180},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 90, '1,2': 108, '1,3': 300, '2,1': 180, '2,2': 216, '3,1': 300},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 90, '1,2': 180, '1,3': 300, '2,1': 108, '2,2': 216, '3,1': 300},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 1, 1], 'numerator': [6]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [6, 30, 18, 10]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [6, 30, 18, 10]},
                'polar_odd': {'denominator': [1, 1, 1], 'numerator': [6]}
            }
        }
    ]
}
