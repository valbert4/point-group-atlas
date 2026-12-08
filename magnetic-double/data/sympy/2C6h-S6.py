# 2C6h-S6 (2C_6h(S_6)): data/json/2C6h-S6.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': False,
            'class': 'C6',
            'element_order': 6,
            'inverse_class': 'bC65',
            'power_map': 'bC3'
        },
        {
            'ambivalent': False,
            'class': 'bC6',
            'element_order': 6,
            'inverse_class': 'C65',
            'power_map': 'bC3'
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
            'class': 'C65',
            'element_order': 6,
            'inverse_class': 'bC6',
            'power_map': 'bC32'
        },
        {
            'ambivalent': False,
            'class': 'bC65',
            'element_order': 6,
            'inverse_class': 'C6',
            'power_map': 'bC32'
        },
        {
            'ambivalent': True,
            'class': 'sh',
            'element_order': 2,
            'inverse_class': 'sh',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'bsh',
            'element_order': 2,
            'inverse_class': 'bsh',
            'power_map': 'E'
        },
        {
            'ambivalent': False,
            'class': 'S3',
            'element_order': 6,
            'inverse_class': 'bS35',
            'power_map': 'bC32'
        },
        {
            'ambivalent': False,
            'class': 'bS3',
            'element_order': 6,
            'inverse_class': 'S35',
            'power_map': 'bC32'
        },
        {
            'ambivalent': False,
            'class': 'S35',
            'element_order': 6,
            'inverse_class': 'bS3',
            'power_map': 'bC3'
        },
        {
            'ambivalent': False,
            'class': 'bS35',
            'element_order': 6,
            'inverse_class': 'S3',
            'power_map': 'bC3'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['Ag', '1E1g', 'Au', '1E1u', 'A3hg', '1E1hg', 'A3hu', '1E1hu'],
        'kind': 'table',
        'products': [
            {
                'a': 'Ag',
                'b': 'A3hg',
                'couplings': [
                    {
                        'c': 'A3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S6#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S6#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': 'A3hu',
                'couplings': [
                    {
                        'c': 'A3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S6#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S6#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': 'A3hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E1hg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A3hg',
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
                        'c': 'A3hg',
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
                        'c': '1E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': 'A3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E1hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A3hu',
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
                        'c': 'A3hu',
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
                        'c': '1E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': 'A3hg',
                'couplings': [
                    {
                        'c': 'A3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S6#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S6#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': 'A3hu',
                'couplings': [
                    {
                        'c': 'A3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S6#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S6#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': 'A3hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E1hg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A3hu',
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
                        'c': 'A3hu',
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
                        'c': '1E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': 'A3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E1hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A3hg',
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
                        'c': 'A3hg',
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
                        'c': '1E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A3hg',
                'b': 'A3hg',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S6#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A3hg',
                'b': '1E1hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A3hg',
                'b': 'A3hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S6#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A3hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E1hg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': Rational(6,1),
                        'c': 'Ag',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S6#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': 'A3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Au',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S6#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A3hu',
                'b': 'A3hu',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S6#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A3hu',
                'b': '1E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hu',
                'b': '1E1hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': Rational(6,1),
                        'c': 'Ag',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S6#/clebsch_gordan/products/54/couplings/0',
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
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(1,1),
                Rational(-1,1)
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(-1,1),
                Rational(1,1)
            ]
        ],
        'classes': [
            ['E'],
            ['bE'],
            ['C3', 'C32'],
            ['bC3', 'bC32'],
            ['i'],
            ['bi'],
            ['S6', 'S65'],
            ['bS6', 'bS65']
        ],
        'rows': [['A3hg'], ['1E1hg', '2E1hg'], ['A3hu'], ['1E1hu', '2E1hu']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A3hg'
        },
        {'case': 'c', 'indicator': 0, 'irrep': '1E1hg', 'partner': '2E1hg'},
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A3hu'
        },
        {'case': 'c', 'indicator': 0, 'irrep': '1E1hu', 'partner': '2E1hu'}
    ],
    'frame': 'magnetic/C6h-S6#/frame',
    'fusion': {
        'corepresentations': ['Ag', '1E1g', 'Au', '1E1u', 'A3hg', '1E1hg', 'A3hu', '1E1hu'],
        'products': [
            {
                'a': 'Ag',
                'b': 'A3hg',
                'terms': [{'corepresentation': 'A3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': 'A3hu',
                'terms': [{'corepresentation': 'A3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': 'A3hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '1E1hg',
                'terms': [
                    {'corepresentation': 'A3hg', 'multiplicity': 2},
                    {'corepresentation': '1E1hg', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1g',
                'b': 'A3hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '1E1hu',
                'terms': [
                    {'corepresentation': 'A3hu', 'multiplicity': 2},
                    {'corepresentation': '1E1hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Au',
                'b': 'A3hg',
                'terms': [{'corepresentation': 'A3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': 'A3hu',
                'terms': [{'corepresentation': 'A3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': 'A3hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '1E1hg',
                'terms': [
                    {'corepresentation': 'A3hu', 'multiplicity': 2},
                    {'corepresentation': '1E1hu', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1u',
                'b': 'A3hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '1E1hu',
                'terms': [
                    {'corepresentation': 'A3hg', 'multiplicity': 2},
                    {'corepresentation': '1E1hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'A3hg',
                'b': 'A3hg',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': 'A3hg',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': 'A3hg',
                'b': 'A3hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': 'A3hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '1E1hg',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 2},
                    {'corepresentation': '1E1g', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1hg',
                'b': 'A3hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '1E1hu',
                'terms': [
                    {'corepresentation': 'Au', 'multiplicity': 2},
                    {'corepresentation': '1E1u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'A3hu',
                'b': 'A3hu',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': 'A3hu',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hu',
                'b': '1E1hu',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 2},
                    {'corepresentation': '1E1g', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2C6h#',
        'H': 'double/2S6#',
        'abstract_type': 'Z_6 x Z_2 x Z_2',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/C6h-S6#',
        'gap_smallgroup_id': [24, 15],
        'hermann_mauguin': "^d6'/m'",
        'magnetic_type': 'III',
        'node': 'n13',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2D_infh1'"},
        'symbol': '2C_6h(S_6)',
        'symmetry_number': 'rotation/C6h#/group/symmetry_number'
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
                    'degree': 6
                },
                {
                    'components': [{'generator': 2, 'q': [1, 1]}, {'generator': 3, 'q': [1, 1]}],
                    'degree': 6,
                    'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                }
            ],
            'real_form': 'non-split',
            'relation': {
                'degree': 12,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(-1,1)},
                    {'exponents': [0, 2, 0], 'value': Rational(-1,1)},
                    {'exponents': [6, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2S6#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'c',
                    'irrep': '1E1g',
                    'module': 'double/2S6#/invariants/binary/semi_invariants/0',
                    'partner': '2E1g'
                },
                {
                    'case': 'c',
                    'irrep': '2E1g',
                    'module': 'double/2S6#/invariants/binary/semi_invariants/1',
                    'partner': '1E1g'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'generator': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}
                            ],
                            'degree': 3
                        },
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1},
                                {'e': Rational(-1,1), 'generator': 2}
                            ],
                            'degree': 3
                        }
                    ],
                    'irrep': 'A3hg',
                    'module': 'double/2S6#/invariants/binary/semi_invariants/2'
                },
                {
                    'case': 'c',
                    'irrep': '1E1hg',
                    'module': 'double/2S6#/invariants/binary/semi_invariants/3',
                    'partner': '2E1hg'
                },
                {
                    'case': 'c',
                    'irrep': '2E1hg',
                    'module': 'double/2S6#/invariants/binary/semi_invariants/4',
                    'partner': '1E1hg'
                }
            ]
        },
        'molien': {
            'irreps': 'double/2S6#/invariants/molien/irreps',
            'levels': [
                {
                    'case': 'c',
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'hilbert_series': 'double/2S6#/invariants/molien/levels/1/hilbert_series',
                    'members': ['1E1hg', '2E1hg']
                },
                {
                    'case': 'c',
                    'corepresentation': '1E1hu',
                    'dim': 2,
                    'hilbert_series': 'double/2S6#/invariants/molien/levels/3/hilbert_series',
                    'members': ['1E1hu', '2E1hu']
                }
            ]
        },
        'two_vectors': 'magnetic/C6h-S6#/invariants/two_vectors',
        'vector_pairs': 'magnetic/C6h-S6#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2C6h-S6.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A3hg',
                'operators': {'terms': [{'irrep': 'Ag', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 0, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 1, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 0, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 0, 2]}
                }
            },
            {
                'blocks': ['1E1hg', '2E1hg'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1E1hg',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': 'Bg', 'multiplicity': 1},
                        {'irrep': '1E2g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 2, 'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 3, 0, 7]},
                    'electric-toroidal': {'count': [0, 1, 0, 5, 0]},
                    'magnetic': {'count': [0, 3, 0, 5, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 0, 5]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 2, 0, 4, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 1, 0, 4, 0, 2, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 3, 0, 2, 0, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [1, 0, 2, 0, 2, 0, 3]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A3hu',
                'operators': {'terms': [{'irrep': 'Ag', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 0, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 1, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 0, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 0, 2]}
                }
            },
            {
                'blocks': ['1E1hu', '2E1hu'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1E1hu',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': 'Bg', 'multiplicity': 1},
                        {'irrep': '1E2g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 2, 'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 3, 0, 7]},
                    'electric-toroidal': {'count': [0, 1, 0, 5, 0]},
                    'magnetic': {'count': [0, 3, 0, 5, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 0, 5]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 2, 0, 4, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 1, 0, 4, 0, 2, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 3, 0, 2, 0, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [1, 0, 2, 0, 2, 0, 3]}
                }
            },
            {
                'dimension': 2,
                'kramers': False,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': 'Bg', 'multiplicity': 1},
                        {'irrep': '1E2g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 2, 'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 3, 0, 7]},
                    'electric-toroidal': {'count': [0, 1, 0, 5, 0]},
                    'magnetic': {'count': [0, 3, 0, 5, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 0, 5]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 2, 0, 4, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 1, 0, 4, 0, 2, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 3, 0, 2, 0, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [1, 0, 2, 0, 2, 0, 3]}
                }
            },
            {
                'dimension': 4,
                'kramers': False,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 4},
                        {'irrep': 'Bg', 'multiplicity': 2},
                        {'irrep': '1E1g', 'multiplicity': 2},
                        {'irrep': '1E2g', 'multiplicity': 3}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 8,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [4, 0, 14, 0, 24]},
                    'electric-toroidal': {'count': [0, 8, 0, 18, 0]},
                    'magnetic': {'count': [0, 8, 0, 20, 0]},
                    'magnetic-toroidal': {'count': [2, 0, 12, 0, 24]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [4, 0, 10, 0, 10, 0, 8]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 8, 0, 10, 0, 10, 0, 4]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 8, 0, 12, 0, 10, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [2, 0, 10, 0, 12, 0, 8]}
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': '1E1hg',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'irrep': 'Bg', 'multiplicity': 1},
                {'irrep': '1E2g', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': '1E1hu',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'irrep': 'Bg', 'multiplicity': 1},
                {'irrep': '1E2g', 'multiplicity': 1}
            ]
        }
    ],
    'monomorphism': {'map': [0, 1, 4, 5, 8, 9, 12, 13, 16, 17, 22, 23]},
    'representative': 2,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C6', 'elements': [2], 'sign': -1},
        {'class': 'bC6', 'elements': [3], 'sign': -1},
        {'class': 'C3', 'elements': [4], 'sign': 1},
        {'class': 'bC3', 'elements': [5], 'sign': 1},
        {'class': 'C2', 'elements': [6], 'sign': -1},
        {'class': 'bC2', 'elements': [7], 'sign': -1},
        {'class': 'C32', 'elements': [8], 'sign': 1},
        {'class': 'bC32', 'elements': [9], 'sign': 1},
        {'class': 'C65', 'elements': [10], 'sign': -1},
        {'class': 'bC65', 'elements': [11], 'sign': -1},
        {'class': 'i', 'elements': [12], 'sign': 1},
        {'class': 'bi', 'elements': [13], 'sign': 1},
        {'class': 'sh', 'elements': [14], 'sign': -1},
        {'class': 'bsh', 'elements': [15], 'sign': -1},
        {'class': 'S6', 'elements': [16], 'sign': 1},
        {'class': 'bS6', 'elements': [17], 'sign': 1},
        {'class': 'S3', 'elements': [18], 'sign': -1},
        {'class': 'bS3', 'elements': [19], 'sign': -1},
        {'class': 'S35', 'elements': [20], 'sign': -1},
        {'class': 'bS35', 'elements': [21], 'sign': -1},
        {'class': 'S65', 'elements': [22], 'sign': 1},
        {'class': 'bS65', 'elements': [23], 'sign': 1}
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2C6h#/spin_orbitals',
        'shells': [
            {
                'functions': ['s'],
                'l': 0,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1hg',
                                'dim': 2,
                                'from': {'irrep': '1E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 's', 'twoMs': 1}], 'mu': 1},
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'function': 's', 'twoMs': -1}
                                        ],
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
                                'corepresentation': '1E1hu',
                                'dim': 2,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'p_z', 'twoMs': 1}], 'mu': 1},
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'function': 'p_z', 'twoMs': -1}
                                        ],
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
                                'corepresentation': 'A3hu',
                                'dim': 1,
                                'from': {'irrep': '1E3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_x', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_y', 'twoMs': 1},
                                            {'e': Rational(1,1), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A3hu',
                                'dim': 1,
                                'from': {'irrep': '1E3hu', 'kappa': 1},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_x', 'twoMs': 1},
                                            {'e': Rational(1,1), 'function': 'p_x', 'twoMs': -1},
                                            {'e': Rational(-1,1), 'function': 'p_y', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1hu',
                                'dim': 2,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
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
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': '1E1u',
                        'partner': '2E1u'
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
                                'corepresentation': '1E1hg',
                                'dim': 2,
                                'from': {'irrep': '1E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'd_z2', 'twoMs': 1}], 'mu': 1},
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'function': 'd_z2', 'twoMs': -1}
                                        ],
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
                                'corepresentation': 'A3hg',
                                'dim': 1,
                                'from': {'irrep': '1E3hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_yz', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_zx', 'twoMs': 1},
                                            {'e': Rational(-1,1), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A3hg',
                                'dim': 1,
                                'from': {'irrep': '1E3hg', 'kappa': 1},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': Rational(1,1), 'function': 'd_yz', 'twoMs': -1},
                                            {'e': Rational(1,1), 'function': 'd_zx', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1hg',
                                'dim': 2,
                                'from': {'irrep': '1E1hg', 'kappa': 1},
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
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': '1E1g',
                        'partner': '2E1g'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'A3hg',
                                'dim': 1,
                                'from': {'irrep': '1E3hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_x2-y2', 'twoMs': 1},
                                            {'e': Rational(-1,1), 'function': 'd_x2-y2', 'twoMs': -1},
                                            {'e': Rational(2,1), 'function': 'd_xy', 'twoMs': 1},
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A3hg',
                                'dim': 1,
                                'from': {'irrep': '1E3hg', 'kappa': 1},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': 1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': 1},
                                            {'e': Rational(2,1), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1hg',
                                'dim': 2,
                                'from': {'irrep': '1E5hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': -1},
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': '1E2g',
                        'partner': '2E2g'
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
                                'corepresentation': '1E1hu',
                                'dim': 2,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'f_z3', 'twoMs': 1}], 'mu': 1},
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'function': 'f_z3', 'twoMs': -1}
                                        ],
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
                                'corepresentation': '1E1hu',
                                'dim': 2,
                                'from': {'irrep': '1E5hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [{'e': Rational(1,1), 'function': 'f_x(x2-3y2)', 'twoMs': 1}],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1hu',
                                'dim': 2,
                                'from': {'irrep': '1E5hu', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [{'e': Rational(1,1), 'function': 'f_y(3x2-y2)', 'twoMs': 1}],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'Bu'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'A3hu',
                                'dim': 1,
                                'from': {'irrep': '1E3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xz2', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': 1},
                                            {'e': Rational(1,1), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A3hu',
                                'dim': 1,
                                'from': {'irrep': '1E3hu', 'kappa': 1},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': Rational(1,1), 'function': 'f_xz2', 'twoMs': -1},
                                            {'e': Rational(-1,1), 'function': 'f_yz2', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1hu',
                                'dim': 2,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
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
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': '1E1u',
                        'partner': '2E1u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'A3hu',
                                'dim': 1,
                                'from': {'irrep': '1E3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {'e': Rational(-1,1), 'function': 'f_z(x2-y2)', 'twoMs': -1},
                                            {'e': Rational(2,1), 'function': 'f_xyz', 'twoMs': 1},
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'A3hu',
                                'dim': 1,
                                'from': {'irrep': '1E3hu', 'kappa': 1},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_z(x2-y2)', 'twoMs': 1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': 1},
                                            {'e': Rational(2,1), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1hu',
                                'dim': 2,
                                'from': {'irrep': '1E5hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_z(x2-y2)', 'twoMs': -1},
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': '1E2u',
                        'partner': '2E2u'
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
                    'corepresentation': '1E1hg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E1hg',
            'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(2,1),
                    'copy': 1,
                    'corepresentation': 'A3hg',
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
                    'corepresentation': 'A3hg',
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
            'irrep': '1E3hg',
            'terms': [{'corepresentation': 'A3hg', 'multiplicity': 2}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1hg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': '1E5hg',
            'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1hu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E1hu',
            'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(2,1),
                    'copy': 1,
                    'corepresentation': 'A3hu',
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
                    'corepresentation': 'A3hu',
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
            'irrep': '1E3hu',
            'terms': [{'corepresentation': 'A3hu', 'multiplicity': 2}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1hu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': '1E5hu',
            'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 88,
            'blocks': [
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 3},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3},
                                {'e': Rational(1,1), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 3},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3},
                                {'e': Rational(-1,1), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 3},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3},
                                {'e': Rational(1,1), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 3},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3},
                                {'e': Rational(-1,1), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 9},
                                {'e': Rational(-1,1), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 9},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 3},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3},
                                {'e': Rational(1,1), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 9},
                                {'e': Rational(1,1), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 9},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': 11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 3,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 3},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3},
                                {'e': Rational(-1,1), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 9},
                                {'e': Rational(-1,1), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 9},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': 11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 4,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 2},
                    'kappa': 5,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 3},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3},
                                {'e': Rational(1,1), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 9},
                                {'e': Rational(1,1), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 9},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 3},
                    'kappa': 5,
                    'twoJ': 15,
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
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 3},
                    'kappa': 6,
                    'twoJ': 15,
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
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': 11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 4,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 2},
                    'kappa': 5,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 3},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3},
                                {'e': Rational(-1,1), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 9},
                                {'e': Rational(-1,1), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 9},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 3},
                    'kappa': 5,
                    'twoJ': 17,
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
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 3},
                    'kappa': 6,
                    'twoJ': 17,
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
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': 11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 4,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 2},
                    'kappa': 5,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 3},
                    'kappa': 6,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -17}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': 17}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 3},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3},
                                {'e': Rational(1,1), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 9},
                                {'e': Rational(1,1), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 9},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 3},
                    'kappa': 5,
                    'twoJ': 19,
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
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 3},
                    'kappa': 6,
                    'twoJ': 19,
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
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': 11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 2},
                    'kappa': 5,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 3},
                    'kappa': 6,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -17}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': 17}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 4},
                    'kappa': 7,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 19}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -19}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 3},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3},
                                {'e': Rational(-1,1), 'twoM': -3}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 9},
                                {'e': Rational(-1,1), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 9},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 3},
                    'kappa': 5,
                    'twoJ': 21,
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
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 3},
                    'kappa': 6,
                    'twoJ': 21,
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
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 4},
                    'kappa': 7,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 21},
                                {'e': Rational(-1,1), 'twoM': -21}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'A3hg',
                    'dim': 1,
                    'from': {'irrep': '1E3hg', 'kappa': 4},
                    'kappa': 8,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': 21},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -21}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': 11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 2},
                    'kappa': 5,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 3},
                    'kappa': 6,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -17}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': 17}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 4},
                    'kappa': 7,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 19}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'twoM': -19}],
                            'mu': 2
                        }
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2C6h#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            {'1E1hg': 1, '1E1hu': 0, 'A3hg': 0, 'A3hu': 0},
            {'1E1hg': 1, '1E1hu': 0, 'A3hg': 2, 'A3hu': 0},
            {'1E1hg': 2, '1E1hu': 0, 'A3hg': 2, 'A3hu': 0},
            {'1E1hg': 3, '1E1hu': 0, 'A3hg': 2, 'A3hu': 0},
            {'1E1hg': 3, '1E1hu': 0, 'A3hg': 4, 'A3hu': 0},
            {'1E1hg': 4, '1E1hu': 0, 'A3hg': 4, 'A3hu': 0},
            {'1E1hg': 5, '1E1hu': 0, 'A3hg': 4, 'A3hu': 0}
        ],
        'twoJ_max': 13,
        'u': [
            {'1E1hg': 0, '1E1hu': 1, 'A3hg': 0, 'A3hu': 0},
            {'1E1hg': 0, '1E1hu': 1, 'A3hg': 0, 'A3hu': 2},
            {'1E1hg': 0, '1E1hu': 2, 'A3hg': 0, 'A3hu': 2},
            {'1E1hg': 0, '1E1hu': 3, 'A3hg': 0, 'A3hu': 2},
            {'1E1hg': 0, '1E1hu': 3, 'A3hg': 0, 'A3hu': 4},
            {'1E1hg': 0, '1E1hu': 4, 'A3hg': 0, 'A3hu': 4},
            {'1E1hg': 0, '1E1hu': 5, 'A3hg': 0, 'A3hu': 4}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/C6h-S6#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n31',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n31',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n31',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n31',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n31',
                'order': 2,
                'record': 'double/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n05',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n31',
                'order': 2,
                'record': 'double/S2b#',
                'symbol': 'S_2b'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n06',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n31',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n07',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n31',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n08',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n31',
                'order': 3,
                'record': 'double/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n31',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n01', 'n04', 'n05'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n31',
                'order': 4,
                'record': 'double/2S2#',
                'symbol': '2S_2'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n01', 'n06', 'n07'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n31',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n02', 'n04', 'n06'],
                'id': 'n12',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n31',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n02', 'n05', 'n07'],
                'id': 'n13',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n31',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n03', 'n04', 'n07'],
                'id': 'n14',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n31',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n03', 'n05', 'n06'],
                'id': 'n15',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n31',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n01', 'n08'],
                'id': 'n16',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n31',
                'order': 6,
                'record': 'double/2C3#',
                'symbol': '2C_3'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n03', 'n08'],
                'id': 'n17',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n31',
                'order': 6,
                'record': 'magnetic-double/C6-C3#',
                'symbol': 'C_6(C_3)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n02', 'n08'],
                'id': 'n18',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n31',
                'order': 6,
                'record': 'magnetic-double/C6-C3#',
                'symbol': 'C_6(C_3)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n04', 'n08'],
                'id': 'n19',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n31',
                'order': 6,
                'record': 'double/S6#',
                'symbol': 'S_6'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n05', 'n08'],
                'id': 'n20',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n31',
                'order': 6,
                'record': 'double/S6b#',
                'symbol': 'S_6b'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n06', 'n08'],
                'id': 'n21',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n31',
                'order': 6,
                'record': 'magnetic-double/C3h-C3#',
                'symbol': 'C_3h(C_3)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n07', 'n08'],
                'id': 'n22',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n31',
                'order': 6,
                'record': 'magnetic-double/C3h-C3#',
                'symbol': 'C_3h(C_3)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n09', 'n10', 'n11', 'n12', 'n13', 'n14', 'n15'],
                'id': 'n23',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n31',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n09', 'n16', 'n17', 'n18'],
                'id': 'n24',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n31',
                'order': 12,
                'record': 'magnetic-double/2C6-C3#',
                'symbol': '2C_6(C_3)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n10', 'n16', 'n19', 'n20'],
                'id': 'n25',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n31',
                'order': 12,
                'record': 'double/2S6#',
                'symbol': '2S_6'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n11', 'n16', 'n21', 'n22'],
                'id': 'n26',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n31',
                'order': 12,
                'record': 'magnetic-double/2C3h-C3#',
                'symbol': '2C_3h(C_3)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n14', 'n17', 'n19', 'n22'],
                'id': 'n27',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n31',
                'order': 12,
                'record': 'magnetic-double/C6h-S6#',
                'symbol': 'C_6h(S_6)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n15', 'n17', 'n20', 'n21'],
                'id': 'n28',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n31',
                'order': 12,
                'record': 'magnetic-double/C6h-S6b#',
                'symbol': 'C_6h(S_6)b'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n12', 'n18', 'n19', 'n21'],
                'id': 'n29',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n31',
                'order': 12,
                'record': 'magnetic-double/C6h-S6#',
                'symbol': 'C_6h(S_6)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n13', 'n18', 'n20', 'n22'],
                'id': 'n30',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n31',
                'order': 12,
                'record': 'magnetic-double/C6h-S6b#',
                'symbol': 'C_6h(S_6)b'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n23', 'n24', 'n25', 'n26', 'n27', 'n28', 'n29', 'n30'],
                'id': 'n31',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n31',
                'order': 24,
                'record': 'magnetic-double/2C6h-S6#',
                'symbol': '2C_6h(S_6)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A3hg',
            'symmetrized_cube': [{'corepresentation': 'A3hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': '1E1hg',
            'symmetrized_cube': [
                {'corepresentation': 'A3hg', 'multiplicity': 2},
                {'corepresentation': '1E1hg', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1E1g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A3hu',
            'symmetrized_cube': [{'corepresentation': 'A3hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': '1E1hu',
            'symmetrized_cube': [
                {'corepresentation': 'A3hu', 'multiplicity': 2},
                {'corepresentation': '1E1hu', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1E1g', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2S6#/character_table/irreps',
    'vector_corepresentations': 'magnetic/C6h-S6#/corepresentations',
    'vector_products': 'magnetic/C6h-S6#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 2, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 2, '1,3': 6, '2,1': 2, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 2, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 8, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A3hg',
            'series': {
                'axial_even': {'denominator': [1, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 14, '1,3': 0, '2,1': 0, '2,2': 24, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 14, '1,3': 20, '2,1': 14, '2,2': 24, '3,1': 20},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 14, '2,2': 24, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 0, '1,3': 20, '2,1': 0, '2,2': 24, '3,1': 20},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1hg',
            'series': {
                'axial_even': {'denominator': [1, 2, 6], 'numerator': [1, 0, 2, 2, 2, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 3], 'numerator': [1, 2, 0, 1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 2, 0, 4, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 0, 2, 0, 4, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 2, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 2, '1,3': 6, '2,1': 2, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 2, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 8, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A3hu',
            'series': {
                'axial_even': {'denominator': [1, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 14, '1,3': 0, '2,1': 0, '2,2': 24, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 14, '1,3': 20, '2,1': 14, '2,2': 24, '3,1': 20},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 14, '2,2': 24, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 0, '1,3': 20, '2,1': 0, '2,2': 24, '3,1': 20},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1hu',
            'series': {
                'axial_even': {'denominator': [1, 2, 6], 'numerator': [1, 0, 2, 2, 2, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 3], 'numerator': [1, 2, 0, 1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 2, 0, 4, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 0, 2, 0, 4, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 14, '1,3': 0, '2,1': 0, '2,2': 24, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 14, '1,3': 20, '2,1': 14, '2,2': 24, '3,1': 20},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 14, '2,2': 24, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 0, '1,3': 20, '2,1': 0, '2,2': 24, '3,1': 20},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 6], 'numerator': [1, 0, 2, 2, 2, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 3], 'numerator': [1, 2, 0, 1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 2, 0, 4, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 0, 2, 0, 4, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 48, '1,3': 0, '2,1': 0, '2,2': 100, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 26, '1,2': 48, '1,3': 82, '2,1': 48, '2,2': 100, '3,1': 82},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 48, '2,2': 100, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 22, '1,2': 0, '1,3': 78, '2,1': 0, '2,2': 100, '3,1': 78},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 6], 'numerator': [4, 4, 6, 4, 6, 4, 4]},
                'axial_odd': {'denominator': [1, 1, 6], 'numerator': [4, 0, 6, 0, 4, 2]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [4, 0, 10, 0, 10, 0, 8]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [4, 0, 10, 0, 10, 0, 8]}
            }
        }
    ]
}
