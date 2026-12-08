# 2D2h-C2v (2D_2h(C_2v)): data/json/2D2h-C2v.json as a Python dict of SymPy values.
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
            'class': 'C2pp',
            'element_order': 2,
            'inverse_class': 'C2pp',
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
        },
        {
            'ambivalent': True,
            'class': 'sd',
            'element_order': 2,
            'inverse_class': 'sd',
            'power_map': 'E'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A1', 'A2', 'B1', 'B2', 'E1h'],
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
                        'pointer': 'double/2C2v#/clebsch_gordan/products/0/couplings/0',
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
                        'phase': '1',
                        'pointer': 'double/2C2v#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2v#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2v#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2v#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2v#/clebsch_gordan/products/4/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2v#/clebsch_gordan/products/4/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2v#/clebsch_gordan/products/4/couplings/3',
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [[Rational(2,1), Rational(-2,1), Rational(0,1), Rational(0,1), Rational(0,1)]],
        'classes': [['E'], ['bE'], ['C2'], ['sv'], ['sd']],
        'rows': [['E1h']]
    },
    'corepresentations': [
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E1h'
        }
    ],
    'frame': 'magnetic/D2h-C2v#/frame',
    'fusion': {
        'corepresentations': ['A1', 'A2', 'B1', 'B2', 'E1h'],
        'products': [
            {'a': 'A1', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'B1', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'B2', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {
                'a': 'E1h',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'B1', 'multiplicity': 1},
                    {'corepresentation': 'B2', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2D2h#',
        'H': 'double/2C2v#',
        'abstract_type': '(Z_4 x Z_2) : Z_2',
        'centralizer': {'normalizer_index': 8, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D2h-C2v#',
        'gap_smallgroup_id': [16, 13],
        'hermann_mauguin': "^dm'mm",
        'magnetic_type': 'III',
        'node': 'n15',
        'normalizer': {'index': 4, 'symbol': "2D_4h1'"},
        'symbol': '2D_2h(C_2v)',
        'symmetry_number': 'rotation/D2h#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 4},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 6}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 12,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(-1,1)},
                    {'exponents': [0, 3, 0], 'value': Rational(-4,1)},
                    {'exponents': [2, 1, 0], 'value': Rational(1,1)}
                ]
            },
            'ring': 'double/2C2v#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 4}
                    ],
                    'irrep': 'A2',
                    'module': 'double/2C2v#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 4}
                    ],
                    'irrep': 'B1',
                    'module': 'double/2C2v#/invariants/binary/semi_invariants/1'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 4}
                    ],
                    'irrep': 'B2',
                    'module': 'double/2C2v#/invariants/binary/semi_invariants/2'
                }
            ]
        },
        'molien': {'irreps': 'double/2C2v#/invariants/molien/irreps', 'levels': []},
        'two_vectors': 'magnetic/D2h-C2v#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D2h-C2v#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D2h-C2v.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E1h',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 1},
                        {'irrep': 'B1u', 'multiplicity': 1},
                        {'irrep': 'B2u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [0, 2],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 2, 2, 5, 3]},
                    'electric-toroidal': {'count': [1, 0, 4, 1, 7]},
                    'magnetic': {'count': [0, 3, 1, 6, 2]},
                    'magnetic-toroidal': {'count': [0, 1, 3, 2, 6]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 2, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [1, 0, 2, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 3, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 1, 3]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 1},
                        {'irrep': 'B1u', 'multiplicity': 1},
                        {'irrep': 'B2u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [0, 2],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 2, 2, 5, 3]},
                    'electric-toroidal': {'count': [1, 0, 4, 1, 7]},
                    'magnetic': {'count': [0, 3, 1, 6, 2]},
                    'magnetic-toroidal': {'count': [0, 1, 3, 2, 6]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 2, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [1, 0, 2, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 3, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 1, 3]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 3},
                        {'irrep': 'B1g', 'multiplicity': 1},
                        {'irrep': 'B2g', 'multiplicity': 1},
                        {'irrep': 'B3g', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 3},
                        {'irrep': 'B1u', 'multiplicity': 3},
                        {'irrep': 'B2u', 'multiplicity': 3},
                        {'irrep': 'B3u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 9,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [3, 7, 9, 17, 15]},
                    'electric-toroidal': {'count': [3, 3, 13, 9, 23]},
                    'magnetic': {'count': [1, 9, 7, 19, 13]},
                    'magnetic-toroidal': {'count': [1, 5, 11, 11, 21]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [3, 7, 3, 3]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [3, 3, 7, 3]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [1, 9, 5, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [1, 5, 9, 1]}
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': 'E1h',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'irrep': 'Au', 'multiplicity': 1},
                {'irrep': 'B1u', 'multiplicity': 1},
                {'irrep': 'B2u', 'multiplicity': 1}
            ]
        }
    ],
    'monomorphism': {'map': [0, 1, 4, 5, 11, 10, 13, 12]},
    'representative': 2,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C2', 'elements': [2, 3], 'sign': -1},
        {'class': 'C2p', 'elements': [4, 5], 'sign': 1},
        {'class': 'C2pp', 'elements': [6, 7], 'sign': -1},
        {'class': 'i', 'elements': [8], 'sign': -1},
        {'class': 'bi', 'elements': [9], 'sign': -1},
        {'class': 'sh', 'elements': [10, 11], 'sign': 1},
        {'class': 'sv', 'elements': [12, 13], 'sign': 1},
        {'class': 'sd', 'elements': [14, 15], 'sign': -1}
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2D2h#/spin_orbitals',
        'shells': [
            {
                'functions': ['s'],
                'l': 0,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 's', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 's', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 's', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 's', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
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
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'p_z', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'p_z', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'p_z', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'p_z', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B1u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'p_y', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'p_y', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'p_y', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'p_y', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B2u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'p_x', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'p_x', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'p_x', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'p_x', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B3u'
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
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'd_z2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_z2', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'd_z2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_z2', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hg', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'd_x2-y2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_x2-y2', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'd_x2-y2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_x2-y2', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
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
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'd_xy', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_xy', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'd_xy', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_xy', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B1g'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'd_zx', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_zx', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'd_zx', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_zx', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B2g'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'd_yz', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_yz', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'd_yz', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'd_yz', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B3g'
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
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_xyz', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_xyz', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'f_xyz', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_xyz', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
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
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_z3', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_z3', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'f_z3', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_z3', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_z(x2-y2)', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_z(x2-y2)', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'f_z(x2-y2)', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_z(x2-y2)', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B1u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_yz2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_yz2', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'f_yz2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_yz2', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_y(3x2-y2)', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_y(3x2-y2)', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'f_y(3x2-y2)', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_y(3x2-y2)', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B2u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_xz2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_xz2', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'f_xz2', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_xz2', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'function': 'f_x(x2-3y2)', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_x(x2-3y2)', 'q': [-1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'function': 'f_x(x2-3y2)', 'q': [1, 1], 'twoMs': 1},
                                            {'function': 'f_x(x2-3y2)', 'q': [1, 1], 'twoMs': -1}
                                        ],
                                        'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B3u'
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
                    'corepresentation': 'E1h',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}
                            ]
                        },
                        {
                            'mu': 2,
                            'terms': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'E1hg',
            'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(2,1),
                    'copy': 1,
                    'corepresentation': 'E1h',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}
                            ]
                        },
                        {
                            'mu': 2,
                            'terms': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'E1hu',
            'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 66,
            'blocks': [
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [-1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [-1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [1, 1], 'twoM': -11}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [-1, 1], 'twoM': -11}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [-1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [-1, 1], 'twoM': -11}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [1, 1], 'twoM': -11}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [-1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [-1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [1, 1], 'twoM': -11}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [-1, 1], 'twoM': -11}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [-1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [1, 1], 'twoM': -15}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [-1, 1], 'twoM': -15}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [-1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [-1, 1], 'twoM': -11}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [1, 1], 'twoM': -11}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [-1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [-1, 1], 'twoM': -15}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [1, 1], 'twoM': -15}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 9},
                    'kappa': 9,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 17}, {'q': [-1, 1], 'twoM': -17}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 17}, {'q': [1, 1], 'twoM': -17}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [-1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [1, 1], 'twoM': -11}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [-1, 1], 'twoM': -11}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [-1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [1, 1], 'twoM': -15}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [-1, 1], 'twoM': -15}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 9},
                    'kappa': 9,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 17}, {'q': [1, 1], 'twoM': -17}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 17}, {'q': [-1, 1], 'twoM': -17}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 10},
                    'kappa': 10,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 19}, {'q': [1, 1], 'twoM': -19}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 19}, {'q': [-1, 1], 'twoM': -19}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [-1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': -1}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': -3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 3}, {'q': [1, 1], 'twoM': -3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [-1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 5}, {'q': [1, 1], 'twoM': -5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [-1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 9}, {'q': [1, 1], 'twoM': -9}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [-1, 1], 'twoM': -11}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 11}, {'q': [1, 1], 'twoM': -11}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [-1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 13}, {'q': [1, 1], 'twoM': -13}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [-1, 1], 'twoM': -15}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 15}, {'q': [1, 1], 'twoM': -15}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 9},
                    'kappa': 9,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 17}, {'q': [-1, 1], 'twoM': -17}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 17}, {'q': [1, 1], 'twoM': -17}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 10},
                    'kappa': 10,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 19}, {'q': [-1, 1], 'twoM': -19}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 19}, {'q': [1, 1], 'twoM': -19}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 11},
                    'kappa': 11,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': 21}, {'q': [-1, 1], 'twoM': -21}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 21}, {'q': [1, 1], 'twoM': -21}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                            'mu': 2
                        }
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2D2h#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [{'E1h': 1}, {'E1h': 2}, {'E1h': 3}, {'E1h': 4}, {'E1h': 5}, {'E1h': 6}, {'E1h': 7}],
        'twoJ_max': 13,
        'u': [{'E1h': 1}, {'E1h': 2}, {'E1h': 3}, {'E1h': 4}, {'E1h': 5}, {'E1h': 6}, {'E1h': 7}]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D2h-C2v#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n19',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n19',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n19',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n19',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n13',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n13',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n17',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n17',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n01', 'n02'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n19',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n19',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n17',
                'class_size': 1,
                'covers': ['n01', 'n03'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n19',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n19',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n19',
                'order': 4,
                'record': 'magnetic-double/2S2-C1#',
                'symbol': '2S_2(C_1)'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n19',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n17',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n19',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01', 'n04'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n19',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n05', 'n06', 'n07'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n19',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n05', 'n08', 'n09'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n19',
                'order': 8,
                'record': 'magnetic-double/2C2h-C1v#',
                'symbol': '2C_2h(C_1v)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n05', 'n10', 'n11'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': True,
                'normalizer': 'n19',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n06', 'n08', 'n11'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n19',
                'order': 8,
                'record': 'magnetic-double/2C2h-C2#',
                'symbol': '2C_2h(C_2)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n06', 'n09', 'n10'],
                'id': 'n16',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n19',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n17',
                'class_size': 1,
                'covers': ['n07', 'n08', 'n10'],
                'id': 'n17',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': True,
                'normalizer': 'n19',
                'order': 8,
                'record': 'magnetic-double/2C2h-C1v#',
                'symbol': '2C_2h(C_1v)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n07', 'n09', 'n11'],
                'id': 'n18',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': True,
                'normalizer': 'n19',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n12', 'n13', 'n14', 'n15', 'n16', 'n17', 'n18'],
                'id': 'n19',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': True,
                'normalizer': 'n19',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2v#',
                'symbol': '2D_2h(C_2v)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E1h',
            'symmetrized_cube': [{'corepresentation': 'E1h', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'B1', 'multiplicity': 1},
                {'corepresentation': 'B2', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2C2v#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D2h-C2v#/corepresentations',
    'vector_products': 'magnetic/D2h-C2v#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 15, '1,3': 7, '2,1': 13, '2,2': 12, '3,1': 7},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 15, '1,3': 9, '2,1': 15, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 5, '1,3': 23, '2,1': 15, '2,2': 12, '3,1': 23},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 6, '1,2': 13, '1,3': 21, '2,1': 5, '2,2': 12, '3,1': 21},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1h',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 3]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 2, 0, 1]},
                'polar_odd': {'denominator': [1, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 15, '1,3': 7, '2,1': 13, '2,2': 12, '3,1': 7},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 15, '1,3': 9, '2,1': 15, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 5, '1,3': 23, '2,1': 15, '2,2': 12, '3,1': 23},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 6, '1,2': 13, '1,3': 21, '2,1': 5, '2,2': 12, '3,1': 21},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 3]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 2, 0, 1]},
                'polar_odd': {'denominator': [1, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 13, '1,2': 48, '1,3': 44, '2,1': 44, '2,2': 60, '3,1': 44},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 15, '1,2': 48, '1,3': 48, '2,1': 48, '2,2': 60, '3,1': 48},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 23, '1,2': 28, '1,3': 76, '2,1': 48, '2,2': 60, '3,1': 76},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 21, '1,2': 44, '1,3': 72, '2,1': 28, '2,2': 60, '3,1': 72},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [3, 0, 3]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [3, 9, 3, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [3, 7, 3, 3]},
                'polar_odd': {'denominator': [1, 2, 2], 'numerator': [3, 2, 1]}
            }
        }
    ]
}
