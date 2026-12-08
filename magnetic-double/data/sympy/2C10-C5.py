# 2C10-C5 (2C_10(C_5)): data/json/2C10-C5.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': False,
            'class': 'C10',
            'element_order': 10,
            'inverse_class': 'bC109',
            'power_map': 'bC5'
        },
        {
            'ambivalent': False,
            'class': 'bC10',
            'element_order': 10,
            'inverse_class': 'C109',
            'power_map': 'bC5'
        },
        {
            'ambivalent': False,
            'class': 'C103',
            'element_order': 10,
            'inverse_class': 'bC107',
            'power_map': 'C53'
        },
        {
            'ambivalent': False,
            'class': 'bC103',
            'element_order': 10,
            'inverse_class': 'C107',
            'power_map': 'C53'
        },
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
            'class': 'C107',
            'element_order': 10,
            'inverse_class': 'bC103',
            'power_map': 'C52'
        },
        {
            'ambivalent': False,
            'class': 'bC107',
            'element_order': 10,
            'inverse_class': 'C103',
            'power_map': 'C52'
        },
        {
            'ambivalent': False,
            'class': 'C109',
            'element_order': 10,
            'inverse_class': 'bC10',
            'power_map': 'bC54'
        },
        {
            'ambivalent': False,
            'class': 'bC109',
            'element_order': 10,
            'inverse_class': 'C10',
            'power_map': 'bC54'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A', '1E1', '1E2', 'A5h', '1E1h', '1E3h'],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': 'A5h',
                'couplings': [
                    {
                        'c': 'A5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': 'A5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 1,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E3h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A5h',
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
                        'c': 'A5h',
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
                        'N': Rational(1,1),
                        'c': '1E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 1,
                                        'k': 2
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': 'A5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E1h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A5h',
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
                        'c': 'A5h',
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
                        'N': Rational(1,1),
                        'c': '1E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 1,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A5h',
                'b': 'A5h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A5h',
                'b': '1E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A5h',
                'b': '1E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 1}]
                            }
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
                        'N': (Rational(4,1) + Rational(2,1)*exp(2*pi*I*Rational(2,5)) + Rational(2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': (Rational(4,1) + Rational(-2,1)*exp(2*pi*I*Rational(2,5)) + Rational(-2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E3h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-2,1)*exp(2*pi*I*Rational(2,5)) + Rational(-2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': (Rational(6,1) + Rational(2,1)*exp(2*pi*I*Rational(2,5)) + Rational(2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 1}]
                            }
                        ],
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
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5)))
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5)))
            ]
        ],
        'classes': [['E'], ['bE'], ['C5', 'C54'], ['bC5', 'bC54'], ['C52', 'C53'], ['bC52', 'bC53']],
        'rows': [['A5h'], ['1E1h', '2E1h'], ['1E3h', '2E3h']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A5h'
        },
        {'case': 'c', 'indicator': 0, 'irrep': '1E1h', 'partner': '2E1h'},
        {'case': 'c', 'indicator': 0, 'irrep': '1E3h', 'partner': '2E3h'}
    ],
    'frame': 'magnetic/C10-C5#/frame',
    'fusion': {
        'corepresentations': ['A', '1E1', '1E2', 'A5h', '1E1h', '1E3h'],
        'products': [
            {'a': 'A', 'b': 'A5h', 'terms': [{'corepresentation': 'A5h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E1h', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E3h', 'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]},
            {
                'a': '1E1',
                'b': 'A5h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E1h',
                'terms': [
                    {'corepresentation': '1E1h', 'multiplicity': 1},
                    {'corepresentation': '1E3h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1',
                'b': '1E3h',
                'terms': [
                    {'corepresentation': 'A5h', 'multiplicity': 2},
                    {'corepresentation': '1E1h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2',
                'b': 'A5h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '1E1h',
                'terms': [
                    {'corepresentation': 'A5h', 'multiplicity': 2},
                    {'corepresentation': '1E3h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2',
                'b': '1E3h',
                'terms': [
                    {'corepresentation': '1E1h', 'multiplicity': 1},
                    {'corepresentation': '1E3h', 'multiplicity': 1}
                ]
            },
            {'a': 'A5h', 'b': 'A5h', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': 'A5h',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': 'A5h',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E1h',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E1', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1h',
                'b': '1E3h',
                'terms': [
                    {'corepresentation': '1E1', 'multiplicity': 1},
                    {'corepresentation': '1E2', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3h',
                'b': '1E3h',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E2', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2C10#',
        'H': 'double/2C5#',
        'abstract_type': 'Z_10 x Z_2',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/C10-C5#',
        'gap_smallgroup_id': [20, 5],
        'hermann_mauguin': "^d10'",
        'magnetic_type': 'III',
        'node': 'n04',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2D_infh1'"},
        'symbol': '2C_10(C_5)',
        'symmetry_number': 'rotation/C10#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {
                    'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                    'degree': 2
                },
                {
                    'components': [{'e': Rational(1,1), 'generator': 2}, {'e': Rational(-1,1), 'generator': 3}],
                    'degree': 10
                },
                {
                    'components': [{'generator': 2, 'q': [1, 1]}, {'generator': 3, 'q': [1, 1]}],
                    'degree': 10,
                    'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                }
            ],
            'real_form': 'non-split',
            'relation': {
                'degree': 20,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(-1,1)},
                    {'exponents': [0, 2, 0], 'value': Rational(-1,1)},
                    {'exponents': [10, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2C5#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'c',
                    'irrep': '1E1',
                    'module': 'double/2C5#/invariants/binary/semi_invariants/0',
                    'partner': '2E1'
                },
                {
                    'case': 'c',
                    'irrep': '2E1',
                    'module': 'double/2C5#/invariants/binary/semi_invariants/1',
                    'partner': '1E1'
                },
                {
                    'case': 'c',
                    'irrep': '1E2',
                    'module': 'double/2C5#/invariants/binary/semi_invariants/2',
                    'partner': '2E2'
                },
                {
                    'case': 'c',
                    'irrep': '2E2',
                    'module': 'double/2C5#/invariants/binary/semi_invariants/3',
                    'partner': '1E2'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'generator': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}
                            ],
                            'degree': 5
                        },
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1},
                                {'e': Rational(-1,1), 'generator': 2}
                            ],
                            'degree': 5
                        }
                    ],
                    'irrep': 'A5h',
                    'module': 'double/2C5#/invariants/binary/semi_invariants/4'
                },
                {
                    'case': 'c',
                    'irrep': '1E1h',
                    'module': 'double/2C5#/invariants/binary/semi_invariants/5',
                    'partner': '2E1h'
                },
                {
                    'case': 'c',
                    'irrep': '2E1h',
                    'module': 'double/2C5#/invariants/binary/semi_invariants/6',
                    'partner': '1E1h'
                },
                {
                    'case': 'c',
                    'irrep': '1E3h',
                    'module': 'double/2C5#/invariants/binary/semi_invariants/7',
                    'partner': '2E3h'
                },
                {
                    'case': 'c',
                    'irrep': '2E3h',
                    'module': 'double/2C5#/invariants/binary/semi_invariants/8',
                    'partner': '1E3h'
                }
            ]
        },
        'molien': {
            'irreps': 'double/2C5#/invariants/molien/irreps',
            'levels': [
                {
                    'case': 'c',
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'hilbert_series': 'double/2C5#/invariants/molien/levels/1/hilbert_series',
                    'members': ['1E1h', '2E1h']
                },
                {
                    'case': 'c',
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'hilbert_series': 'double/2C5#/invariants/molien/levels/2/hilbert_series',
                    'members': ['1E3h', '2E3h']
                }
            ]
        },
        'two_vectors': 'magnetic/C10-C5#/invariants/two_vectors',
        'vector_pairs': 'magnetic/C10-C5#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2C10-C5.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A5h',
                'operators': {'terms': [{'irrep': 'A', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 10], 'numerator': [0, 0, 0, 0, 0, 2]},
                    'magnetic-toroidal': {'denominator': [1, 10], 'numerator': [0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'blocks': ['1E1h', '2E1h'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1E1h',
                'operators': {
                    'terms': [
                        {'irrep': 'A', 'multiplicity': 1},
                        {'irrep': 'B', 'multiplicity': 1},
                        {'irrep': '1E4', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 4, 'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 3]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 3]},
                    'magnetic': {'count': [1, 3, 3, 3, 3]},
                    'magnetic-toroidal': {'count': [1, 3, 3, 3, 3]}
                },
                'series': {
                    'electric': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 2, 2, 2, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 2, 2, 2, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 10], 'numerator': [1, 2, 0, 0, 0, 2, 0, 0, 0, 2, 1]},
                    'magnetic-toroidal': {'denominator': [1, 10], 'numerator': [1, 2, 0, 0, 0, 2, 0, 0, 0, 2, 1]}
                }
            },
            {
                'blocks': ['1E3h', '2E3h'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1E3h',
                'operators': {
                    'terms': [
                        {'irrep': 'A', 'multiplicity': 1},
                        {'irrep': 'B', 'multiplicity': 1},
                        {'irrep': '1E2', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 2, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {
                        'electric': [2],
                        'electric-toroidal': [2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 3, 3, 3]},
                    'electric-toroidal': {'count': [1, 1, 3, 3, 3]},
                    'magnetic': {'count': [1, 1, 1, 3, 3]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 3, 3]}
                },
                'series': {
                    'electric': {'denominator': [1, 10], 'numerator': [1, 0, 2, 0, 0, 2, 0, 0, 2, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 10], 'numerator': [1, 0, 2, 0, 0, 2, 0, 0, 2, 0, 1]},
                    'magnetic': {'denominator': [1, 10], 'numerator': [1, 0, 0, 2, 0, 2, 0, 2, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 10], 'numerator': [1, 0, 0, 2, 0, 2, 0, 2, 0, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'kramers': False,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A', 'multiplicity': 1},
                        {'irrep': 'B', 'multiplicity': 1},
                        {'irrep': '1E4', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 4, 'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 3]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 3]},
                    'magnetic': {'count': [1, 3, 3, 3, 3]},
                    'magnetic-toroidal': {'count': [1, 3, 3, 3, 3]}
                },
                'series': {
                    'electric': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 2, 2, 2, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 2, 2, 2, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 10], 'numerator': [1, 2, 0, 0, 0, 2, 0, 0, 0, 2, 1]},
                    'magnetic-toroidal': {'denominator': [1, 10], 'numerator': [1, 2, 0, 0, 0, 2, 0, 0, 0, 2, 1]}
                }
            },
            {
                'dimension': 4,
                'kramers': False,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A', 'multiplicity': 2},
                        {'irrep': 'B', 'multiplicity': 2},
                        {'irrep': '1E1', 'multiplicity': 1},
                        {'irrep': '1E2', 'multiplicity': 2},
                        {'irrep': '1E3', 'multiplicity': 1},
                        {'irrep': '1E4', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 6,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 4, 8, 10, 14]},
                    'electric-toroidal': {'count': [2, 4, 8, 10, 14]},
                    'magnetic': {'count': [2, 6, 8, 12, 14]},
                    'magnetic-toroidal': {'count': [2, 6, 8, 12, 14]}
                },
                'series': {
                    'electric': {'denominator': [1, 10], 'numerator': [2, 2, 4, 2, 4, 4, 4, 2, 4, 2, 2]},
                    'electric-toroidal': {'denominator': [1, 10], 'numerator': [2, 2, 4, 2, 4, 4, 4, 2, 4, 2, 2]},
                    'magnetic': {'denominator': [1, 10], 'numerator': [2, 4, 2, 4, 2, 4, 2, 4, 2, 4, 2]},
                    'magnetic-toroidal': {'denominator': [1, 10], 'numerator': [2, 4, 2, 4, 2, 4, 2, 4, 2, 4, 2]}
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': '1E1h',
            'terms': [
                {'irrep': 'A', 'multiplicity': 1},
                {'irrep': 'B', 'multiplicity': 1},
                {'irrep': '1E4', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': '1E3h',
            'terms': [
                {'irrep': 'A', 'multiplicity': 1},
                {'irrep': 'B', 'multiplicity': 1},
                {'irrep': '1E2', 'multiplicity': 1}
            ]
        }
    ],
    'monomorphism': {'map': [0, 1, 4, 5, 8, 9, 12, 13, 16, 17]},
    'representative': 2,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C10', 'elements': [2], 'sign': -1},
        {'class': 'bC10', 'elements': [3], 'sign': -1},
        {'class': 'C5', 'elements': [4], 'sign': 1},
        {'class': 'bC5', 'elements': [5], 'sign': 1},
        {'class': 'C103', 'elements': [6], 'sign': -1},
        {'class': 'bC103', 'elements': [7], 'sign': -1},
        {'class': 'C52', 'elements': [8], 'sign': 1},
        {'class': 'bC52', 'elements': [9], 'sign': 1},
        {'class': 'C2', 'elements': [10], 'sign': -1},
        {'class': 'bC2', 'elements': [11], 'sign': -1},
        {'class': 'C53', 'elements': [12], 'sign': 1},
        {'class': 'bC53', 'elements': [13], 'sign': 1},
        {'class': 'C107', 'elements': [14], 'sign': -1},
        {'class': 'bC107', 'elements': [15], 'sign': -1},
        {'class': 'C54', 'elements': [16], 'sign': 1},
        {'class': 'bC54', 'elements': [17], 'sign': 1},
        {'class': 'C109', 'elements': [18], 'sign': -1},
        {'class': 'bC109', 'elements': [19], 'sign': -1}
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2C10#/spin_orbitals',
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
                                'from': {'irrep': '1E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 's', 'twoMs': 1}], 'mu': 1},
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'function': 's', 'twoMs': -1}
                                        ],
                                        'mu': 2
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
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'p_z', 'twoMs': 1}], 'mu': 1},
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'function': 'p_z', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'p_x', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20))), 'function': 'p_x', 'twoMs': 1},
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                                'function': 'p_y',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E3h',
                                'dim': 2,
                                'from': {'irrep': '1E3h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'function': 'p_x', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': '1E1',
                        'partner': '2E1'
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
                                'from': {'irrep': '1E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'd_z2', 'twoMs': 1}], 'mu': 1},
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'function': 'd_z2', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_yz', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20))), 'function': 'd_yz', 'twoMs': 1},
                                            {
                                                'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                                'function': 'd_zx',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E3h',
                                'dim': 2,
                                'from': {'irrep': '1E3h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'function': 'd_yz', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': '1E1',
                        'partner': '2E1'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'A5h',
                                'dim': 1,
                                'from': {'irrep': '1E5h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': 1},
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': 1},
                                            {'e': Rational(2,1), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A5h',
                                'dim': 1,
                                'from': {'irrep': '1E5h', 'kappa': 1},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_x2-y2', 'twoMs': 1},
                                            {'e': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': -1},
                                            {'e': Rational(-2,1), 'function': 'd_xy', 'twoMs': 1},
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E3h',
                                'dim': 2,
                                'from': {'irrep': '1E3h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': -1},
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(2,5))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': '1E2',
                        'partner': '2E2'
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
                                'from': {'irrep': '1E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'f_z3', 'twoMs': 1}], 'mu': 1},
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'function': 'f_z3', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_xz2', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20))), 'function': 'f_xz2', 'twoMs': 1},
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                                'function': 'f_yz2',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E3h',
                                'dim': 2,
                                'from': {'irrep': '1E3h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'function': 'f_xz2', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': '1E1',
                        'partner': '2E1'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'A5h',
                                'dim': 1,
                                'from': {'irrep': '1E5h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_z(x2-y2)', 'twoMs': 1},
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': 1},
                                            {'e': Rational(2,1), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A5h',
                                'dim': 1,
                                'from': {'irrep': '1E5h', 'kappa': 1},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {'e': Rational(1,1), 'function': 'f_z(x2-y2)', 'twoMs': -1},
                                            {'e': Rational(-2,1), 'function': 'f_xyz', 'twoMs': 1},
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E3h',
                                'dim': 2,
                                'from': {'irrep': '1E3h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_z(x2-y2)', 'twoMs': -1},
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(2,5))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': '1E2',
                        'partner': '2E2'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'A5h',
                                'dim': 1,
                                'from': {'irrep': '1E5h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {'e': Rational(-1,1), 'function': 'f_x(x2-3y2)', 'twoMs': -1},
                                            {'e': Rational(1,1), 'function': 'f_y(3x2-y2)', 'twoMs': 1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A5h',
                                'dim': 1,
                                'from': {'irrep': '1E5h', 'kappa': 1},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_x(x2-3y2)', 'twoMs': 1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            },
                                            {'e': Rational(1,1), 'function': 'f_y(3x2-y2)', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E3h',
                                'dim': 2,
                                'from': {'irrep': '1E7h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_x(x2-3y2)', 'twoMs': -1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': '1E3',
                        'partner': '2E3'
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
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E1h',
            'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E3h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E3h',
            'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(2,1),
                    'copy': 1,
                    'corepresentation': 'A5h',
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
                    'corepresentation': 'A5h',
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
            'irrep': '1E5h',
            'terms': [{'corepresentation': 'A5h', 'multiplicity': 2}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E3h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': '1E7h',
            'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': '1E9h',
            'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 79,
            'blocks': [
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 5},
                                {'e': Rational(1,1), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 5},
                                {'e': Rational(-1,1), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 5},
                                {'e': Rational(1,1), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': 9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 5},
                                {'e': Rational(-1,1), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': 9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 5},
                                {'e': Rational(1,1), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': 9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 5},
                                {'e': Rational(-1,1), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 15},
                                {'e': Rational(-1,1), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 15},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': 9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 5},
                                {'e': Rational(1,1), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 15},
                                {'e': Rational(1,1), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 15},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': 9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -17}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': 17}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 1},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 5},
                                {'e': Rational(-1,1), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 15},
                                {'e': Rational(-1,1), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 15},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -19}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': 19}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 1},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': 9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -17}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': 17}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 1},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 5},
                                {'e': Rational(1,1), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 15},
                                {'e': Rational(1,1), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A5h',
                    'dim': 1,
                    'from': {'irrep': '1E5h', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 15},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -19}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': 19}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 21}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': -21}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 1},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': 9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 2},
                    'kappa': 5,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -17}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': 17}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 1},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2C10#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            {'1E1h': 1, '1E3h': 0, 'A5h': 0},
            {'1E1h': 1, '1E3h': 1, 'A5h': 0},
            {'1E1h': 1, '1E3h': 1, 'A5h': 2},
            {'1E1h': 1, '1E3h': 2, 'A5h': 2},
            {'1E1h': 2, '1E3h': 2, 'A5h': 2},
            {'1E1h': 3, '1E3h': 2, 'A5h': 2},
            {'1E1h': 3, '1E3h': 3, 'A5h': 2}
        ],
        'twoJ_max': 13,
        'u': [
            {'1E1h': 1, '1E3h': 0, 'A5h': 0},
            {'1E1h': 1, '1E3h': 1, 'A5h': 0},
            {'1E1h': 1, '1E3h': 1, 'A5h': 2},
            {'1E1h': 1, '1E3h': 2, 'A5h': 2},
            {'1E1h': 2, '1E3h': 2, 'A5h': 2},
            {'1E1h': 3, '1E3h': 2, 'A5h': 2},
            {'1E1h': 3, '1E3h': 3, 'A5h': 2}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/C10-C5#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n09',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n09',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n09',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n09',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n09',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n05',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n09',
                'order': 5,
                'record': 'double/C5#',
                'symbol': 'C_5'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n01', 'n05'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n09',
                'order': 10,
                'record': 'double/2C5#',
                'symbol': '2C_5'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n02', 'n05'],
                'id': 'n07',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n09',
                'order': 10,
                'record': 'magnetic-double/C10-C5#',
                'symbol': 'C_10(C_5)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n03', 'n05'],
                'id': 'n08',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n09',
                'order': 10,
                'record': 'magnetic-double/C10-C5#',
                'symbol': 'C_10(C_5)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n04', 'n06', 'n07', 'n08'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n09',
                'order': 20,
                'record': 'magnetic-double/2C10-C5#',
                'symbol': '2C_10(C_5)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A5h',
            'symmetrized_cube': [{'corepresentation': 'A5h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1E1h',
            'symmetrized_cube': [
                {'corepresentation': '1E1h', 'multiplicity': 1},
                {'corepresentation': '1E3h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E1', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1E3h',
            'symmetrized_cube': [
                {'corepresentation': '1E1h', 'multiplicity': 1},
                {'corepresentation': '1E3h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E2', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2C5#/character_table/irreps',
    'vector_corepresentations': 'magnetic/C10-C5#/corepresentations',
    'vector_products': 'magnetic/C10-C5#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A5h',
            'series': {
                'axial_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 5], 'numerator': [1, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 5], 'numerator': [1, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 7, '1,2': 12, '1,3': 16, '2,1': 4, '2,2': 10, '3,1': 16},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 8, '2,1': 12, '2,2': 10, '3,1': 8},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 8, '2,1': 12, '2,2': 10, '3,1': 8},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 4, '1,3': 16, '2,1': 12, '2,2': 10, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1h',
            'series': {
                'axial_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 2, 2, 2, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 5], 'numerator': [1, 3, 0, 0, 2, 1, 1]},
                'polar_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 2, 2, 2, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 5], 'numerator': [1, 3, 0, 0, 2, 1, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 6, '1,3': 10, '2,1': 8, '2,2': 18, '3,1': 10},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 6, '1,3': 14, '2,1': 6, '2,2': 18, '3,1': 14},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 6, '1,3': 14, '2,1': 6, '2,2': 18, '3,1': 14},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 8, '1,3': 10, '2,1': 6, '2,2': 18, '3,1': 10},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E3h',
            'series': {
                'axial_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 2, 0, 0, 2, 0, 0, 2, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 5], 'numerator': [1, 0, 2, 0, 0, 1]},
                'polar_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 2, 0, 0, 2, 0, 0, 2, 0, 1]},
                'polar_odd': {'denominator': [1, 2, 5], 'numerator': [1, 0, 2, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 7, '1,2': 12, '1,3': 16, '2,1': 4, '2,2': 10, '3,1': 16},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 8, '2,1': 12, '2,2': 10, '3,1': 8},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 8, '2,1': 12, '2,2': 10, '3,1': 8},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 4, '1,3': 16, '2,1': 12, '2,2': 10, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 2, 2, 2, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 5], 'numerator': [1, 3, 0, 0, 2, 1, 1]},
                'polar_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 2, 2, 2, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 5], 'numerator': [1, 3, 0, 0, 2, 1, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 16, '1,2': 32, '1,3': 50, '2,1': 26, '2,2': 56, '3,1': 50},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 14, '1,2': 32, '1,3': 46, '2,1': 32, '2,2': 56, '3,1': 46},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 14, '1,2': 32, '1,3': 46, '2,1': 32, '2,2': 56, '3,1': 46},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 16, '1,2': 26, '1,3': 50, '2,1': 32, '2,2': 56, '3,1': 50},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 10], 'numerator': [2, 2, 4, 2, 4, 4, 4, 2, 4, 2, 2]},
                'axial_odd': {'denominator': [1, 2, 5], 'numerator': [2, 4, 2, 4, 2, 2]},
                'polar_even': {'denominator': [1, 2, 10], 'numerator': [2, 2, 4, 2, 4, 4, 4, 2, 4, 2, 2]},
                'polar_odd': {'denominator': [1, 2, 5], 'numerator': [2, 4, 2, 4, 2, 2]}
            }
        }
    ]
}
