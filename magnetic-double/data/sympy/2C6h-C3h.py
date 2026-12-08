# 2C6h-C3h (2C_6h(C_3h)): data/json/2C6h-C3h.json as a Python dict of SymPy values.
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
            'ambivalent': False,
            'class': 'S6',
            'element_order': 12,
            'inverse_class': 'bS65',
            'power_map': 'C3'
        },
        {
            'ambivalent': False,
            'class': 'bS6',
            'element_order': 12,
            'inverse_class': 'S65',
            'power_map': 'C3'
        },
        {
            'ambivalent': False,
            'class': 'S65',
            'element_order': 12,
            'inverse_class': 'bS6',
            'power_map': 'C32'
        },
        {
            'ambivalent': False,
            'class': 'bS65',
            'element_order': 12,
            'inverse_class': 'S6',
            'power_map': 'C32'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['Ap', '1E1p', 'App', '1E1pp', 'E1hp', 'E3hp', 'E5hp'],
        'kind': 'table',
        'products': [
            {
                'a': 'Ap',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3h#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3h#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3h#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3h#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3h#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3h#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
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
                'a': 'App',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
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
                'a': 'App',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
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
                'a': '1E1pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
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
                'a': 'E1hp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ap',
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
                        'c': 'Ap',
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
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3h#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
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
                'a': 'E1hp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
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
                        'separation': 'row order'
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
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E3hp',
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
            },
            {
                'a': 'E3hp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C3h#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ap',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': Rational(6,1),
                        'c': 'Ap',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}]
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
                Rational(2,1),
                Rational(-2,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(0,1),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(0,1),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
            ]
        ],
        'classes': [
            ['E'],
            ['bE'],
            ['C3', 'C32'],
            ['bC3', 'bC32'],
            ['sh', 'bsh'],
            ['S3', 'S35'],
            ['bS3', 'bS35']
        ],
        'rows': [['E1hp', 'E1hpp'], ['E3hp', 'E3hpp'], ['E5hp', 'E5hpp']]
    },
    'corepresentations': [
        {'case': 'c', 'indicator': 0, 'irrep': 'E1hp', 'partner': 'E1hpp'},
        {'case': 'c', 'indicator': 0, 'irrep': 'E3hp', 'partner': 'E3hpp'},
        {'case': 'c', 'indicator': 0, 'irrep': 'E5hp', 'partner': 'E5hpp'}
    ],
    'frame': 'magnetic/C6h-C3h#/frame',
    'fusion': {
        'corepresentations': ['Ap', '1E1p', 'App', '1E1pp', 'E1hp', 'E3hp', 'E5hp'],
        'products': [
            {
                'a': 'Ap',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E1hp',
                'terms': [
                    {'corepresentation': 'E3hp', 'multiplicity': 1},
                    {'corepresentation': 'E5hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1p',
                'b': 'E3hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E5hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1p',
                'b': 'E5hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E3hp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'App',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E1hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E3hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E3hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E5hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E5hp',
                'terms': [
                    {'corepresentation': 'E3hp', 'multiplicity': 1},
                    {'corepresentation': 'E5hp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E1hp',
                'terms': [
                    {'corepresentation': 'Ap', 'multiplicity': 2},
                    {'corepresentation': '1E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E3hp',
                'terms': [
                    {'corepresentation': '1E1p', 'multiplicity': 1},
                    {'corepresentation': '1E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E5hp',
                'terms': [
                    {'corepresentation': '1E1p', 'multiplicity': 1},
                    {'corepresentation': 'App', 'multiplicity': 2}
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E3hp',
                'terms': [
                    {'corepresentation': 'Ap', 'multiplicity': 2},
                    {'corepresentation': 'App', 'multiplicity': 2}
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E5hp',
                'terms': [
                    {'corepresentation': '1E1p', 'multiplicity': 1},
                    {'corepresentation': '1E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E5hp',
                'terms': [
                    {'corepresentation': 'Ap', 'multiplicity': 2},
                    {'corepresentation': '1E1pp', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2C6h#',
        'H': 'double/2C3h#',
        'abstract_type': 'double/2C6h#/group/abstract_type',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/C6h-C3h#',
        'gap_smallgroup_id': 'double/2C6h#/group/gap_smallgroup_id',
        'hermann_mauguin': "^d6'/m",
        'magnetic_type': 'III',
        'node': 'n14',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2D_infh1'"},
        'symbol': '2C_6h(C_3h)',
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
                    'components': [{'e': Rational(1,1), 'generator': 2}, {'e': Rational(1,1), 'generator': 3}],
                    'degree': 12
                },
                {
                    'components': [{'generator': 2, 'q': [1, 1]}, {'generator': 3, 'q': [-1, 1]}],
                    'degree': 12,
                    'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                }
            ],
            'real_form': 'non-split',
            'relation': {
                'degree': 24,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(-1,1)},
                    {'exponents': [0, 2, 0], 'value': Rational(-1,1)},
                    {'exponents': [12, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2C3h#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'c',
                    'irrep': '1E1p',
                    'module': 'double/2C3h#/invariants/binary/semi_invariants/0',
                    'partner': '2E1p'
                },
                {
                    'case': 'c',
                    'irrep': '2E1p',
                    'module': 'double/2C3h#/invariants/binary/semi_invariants/1',
                    'partner': '1E1p'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': Rational(1,1), 'generator': 1}, {'e': Rational(-1,1), 'generator': 2}],
                            'degree': 6
                        },
                        {
                            'components': [{'generator': 1, 'q': [1, 1]}, {'generator': 2, 'q': [1, 1]}],
                            'degree': 6,
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                        }
                    ],
                    'irrep': 'App',
                    'module': 'double/2C3h#/invariants/binary/semi_invariants/2'
                },
                {
                    'case': 'c',
                    'irrep': '1E1pp',
                    'module': 'double/2C3h#/invariants/binary/semi_invariants/3',
                    'partner': '2E1pp'
                },
                {
                    'case': 'c',
                    'irrep': '2E1pp',
                    'module': 'double/2C3h#/invariants/binary/semi_invariants/4',
                    'partner': '1E1pp'
                },
                {
                    'case': 'c',
                    'irrep': 'E1hp',
                    'module': 'double/2C3h#/invariants/binary/semi_invariants/5',
                    'partner': 'E1hpp'
                },
                {
                    'case': 'c',
                    'irrep': 'E3hp',
                    'module': 'double/2C3h#/invariants/binary/semi_invariants/6',
                    'partner': 'E3hpp'
                },
                {
                    'case': 'c',
                    'irrep': 'E5hp',
                    'module': 'double/2C3h#/invariants/binary/semi_invariants/7',
                    'partner': 'E5hpp'
                },
                {
                    'case': 'c',
                    'irrep': 'E1hpp',
                    'module': 'double/2C3h#/invariants/binary/semi_invariants/8',
                    'partner': 'E1hp'
                },
                {
                    'case': 'c',
                    'irrep': 'E3hpp',
                    'module': 'double/2C3h#/invariants/binary/semi_invariants/9',
                    'partner': 'E3hp'
                },
                {
                    'case': 'c',
                    'irrep': 'E5hpp',
                    'module': 'double/2C3h#/invariants/binary/semi_invariants/10',
                    'partner': 'E5hp'
                }
            ]
        },
        'molien': {
            'irreps': 'double/2C3h#/invariants/molien/irreps',
            'levels': [
                {
                    'case': 'c',
                    'corepresentation': 'E1hp',
                    'dim': 2,
                    'hilbert_series': 'double/2C3h#/invariants/molien/levels/0/hilbert_series',
                    'members': ['E1hp', 'E1hpp']
                },
                {
                    'case': 'c',
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'hilbert_series': 'double/2C3h#/invariants/molien/levels/1/hilbert_series',
                    'members': ['E3hp', 'E3hpp']
                },
                {
                    'case': 'c',
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'hilbert_series': 'double/2C3h#/invariants/molien/levels/2/hilbert_series',
                    'members': ['E5hp', 'E5hpp']
                }
            ]
        },
        'two_vectors': 'magnetic/C6h-C3h#/invariants/two_vectors',
        'vector_pairs': 'magnetic/C6h-C3h#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2C6h-C3h.json.gz',
        'levels': [
            {
                'blocks': ['E1hp', 'E1hpp'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': 'E1hp',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': 'Bu', 'multiplicity': 1},
                        {'irrep': '1E2u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 2, 'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric-toroidal': [2], 'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 4, 1]},
                    'electric-toroidal': {'count': [0, 1, 2, 1, 6]},
                    'magnetic': {'count': [0, 3, 0, 3, 2]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 2, 3]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 0, 4, 0, 2, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 1, 2, 0, 4, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 3, 0, 0, 2, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [1, 0, 2, 2, 0, 0, 3]}
                }
            },
            {
                'blocks': ['E3hp', 'E3hpp'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': 'E3hp',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 2},
                        {'irrep': 'Bu', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [0, 2],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 2, 1, 4, 1]},
                    'electric-toroidal': {'count': [2, 1, 2, 1, 4]},
                    'magnetic': {'count': [0, 1, 0, 5, 2]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 2, 5]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 2, 0, 2, 0, 0, 1, 2]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [2, 1, 0, 0, 2, 0, 2, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 1, 0, 4, 2, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [1, 0, 0, 2, 4, 0, 1]}
                }
            },
            {
                'blocks': ['E5hp', 'E5hpp'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': 'E5hp',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': 'Bu', 'multiplicity': 1},
                        {'irrep': '1E2u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 2, 'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric-toroidal': [2], 'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 4, 1]},
                    'electric-toroidal': {'count': [0, 1, 2, 1, 6]},
                    'magnetic': {'count': [0, 3, 0, 3, 2]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 2, 3]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 0, 4, 0, 2, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 1, 2, 0, 4, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 3, 0, 0, 2, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [1, 0, 2, 2, 0, 0, 3]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': 'Bu', 'multiplicity': 1},
                        {'irrep': '1E2u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 2, 'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric-toroidal': [2], 'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 4, 1]},
                    'electric-toroidal': {'count': [0, 1, 2, 1, 6]},
                    'magnetic': {'count': [0, 3, 0, 3, 2]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 2, 3]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 0, 4, 0, 2, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 1, 2, 0, 4, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 3, 0, 0, 2, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [1, 0, 2, 2, 0, 0, 3]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 2},
                        {'irrep': '1E1g', 'multiplicity': 1},
                        {'irrep': '1E2g', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 2},
                        {'irrep': 'Bu', 'multiplicity': 2},
                        {'irrep': '1E1u', 'multiplicity': 1},
                        {'irrep': '1E2u', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 6,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 4, 6, 12, 8]},
                    'electric-toroidal': {'count': [2, 4, 8, 6, 16]},
                    'magnetic': {'count': [0, 6, 4, 12, 10]},
                    'magnetic-toroidal': {'count': [2, 2, 8, 8, 14]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [2, 4, 4, 8, 2, 6, 4, 2]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [2, 4, 6, 2, 8, 4, 4, 2]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 6, 4, 6, 6, 6, 2, 2]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [2, 2, 6, 6, 6, 4, 6]}
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': 'E1hp',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'irrep': 'Bu', 'multiplicity': 1},
                {'irrep': '1E2u', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': 'E3hp',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'irrep': 'Au', 'multiplicity': 2},
                {'irrep': 'Bu', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': 'E5hp',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'irrep': 'Bu', 'multiplicity': 1},
                {'irrep': '1E2u', 'multiplicity': 1}
            ]
        }
    ],
    'monomorphism': {'map': [0, 1, 4, 5, 8, 9, 14, 15, 18, 19, 20, 21]},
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
        {'class': 'i', 'elements': [12], 'sign': -1},
        {'class': 'bi', 'elements': [13], 'sign': -1},
        {'class': 'sh', 'elements': [14], 'sign': 1},
        {'class': 'bsh', 'elements': [15], 'sign': 1},
        {'class': 'S6', 'elements': [16], 'sign': -1},
        {'class': 'bS6', 'elements': [17], 'sign': -1},
        {'class': 'S3', 'elements': [18], 'sign': 1},
        {'class': 'bS3', 'elements': [19], 'sign': 1},
        {'class': 'S35', 'elements': [20], 'sign': 1},
        {'class': 'bS35', 'elements': [21], 'sign': 1},
        {'class': 'S65', 'elements': [22], 'sign': -1},
        {'class': 'bS65', 'elements': [23], 'sign': -1}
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
                                'corepresentation': 'E1hp',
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
                                'corepresentation': 'E5hp',
                                'dim': 2,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'p_z', 'twoMs': -1}], 'mu': 1},
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                                'function': 'p_z',
                                                'twoMs': 1
                                            }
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
                                'corepresentation': 'E3hp',
                                'dim': 2,
                                'from': {'irrep': '1E3hu', 'kappa': 1},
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
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_x', 'twoMs': -1},
                                            {'e': Rational(1,1), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E5hp',
                                'dim': 2,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                                'function': 'p_x',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'p_y',
                                                'twoMs': -1
                                            }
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
                                'corepresentation': 'E1hp',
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
                                'corepresentation': 'E1hp',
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
                            },
                            {
                                'corepresentation': 'E3hp',
                                'dim': 2,
                                'from': {'irrep': '1E3hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_yz', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': Rational(1,1), 'function': 'd_zx', 'twoMs': 1}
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
                                'corepresentation': 'E3hp',
                                'dim': 2,
                                'from': {'irrep': '1E3hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': 1},
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            },
                                            {'e': Rational(2,1), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E5hp',
                                'dim': 2,
                                'from': {'irrep': '1E5hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': 1},
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(2,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'd_xy',
                                                'twoMs': -1
                                            }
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
                                'corepresentation': 'E5hp',
                                'dim': 2,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'f_z3', 'twoMs': -1}], 'mu': 1},
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                                'function': 'f_z3',
                                                'twoMs': 1
                                            }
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
                                'corepresentation': 'E1hp',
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
                                'corepresentation': 'E1hp',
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
                                'corepresentation': 'E3hp',
                                'dim': 2,
                                'from': {'irrep': '1E3hu', 'kappa': 1},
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
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xz2', 'twoMs': -1},
                                            {'e': Rational(1,1), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E5hp',
                                'dim': 2,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                                'function': 'f_xz2',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'f_yz2',
                                                'twoMs': -1
                                            }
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
                                'corepresentation': 'E1hp',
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
                            },
                            {
                                'corepresentation': 'E3hp',
                                'dim': 2,
                                'from': {'irrep': '1E3hu', 'kappa': 1},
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
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {'e': Rational(-2,1), 'function': 'f_xyz', 'twoMs': 1}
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
                    'corepresentation': 'E1hp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E1hg',
            'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E3hp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': '1E3hg',
            'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E5hp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {
                            'mu': 2,
                            'terms': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'i': 2
                                }
                            ]
                        }
                    ]
                }
            ],
            'irrep': '1E5hg',
            'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E5hp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {
                            'mu': 2,
                            'terms': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'i': 1
                                }
                            ]
                        }
                    ]
                }
            ],
            'irrep': '1E1hu',
            'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E3hp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E3hu',
            'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1hp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': '1E5hu',
            'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 66,
            'blocks': [
                {
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 7
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 7
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 7
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 7
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 15}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 7
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 15}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 7
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -17
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 15}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 7
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -17
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -19}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 19
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 15}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3hp',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 21}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -21}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 7
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -17
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5hp',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -19}], 'mu': 1},
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 19
                                }
                            ],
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
            {'E1hp': 1, 'E3hp': 0, 'E5hp': 0},
            {'E1hp': 1, 'E3hp': 1, 'E5hp': 0},
            {'E1hp': 1, 'E3hp': 1, 'E5hp': 1},
            {'E1hp': 1, 'E3hp': 1, 'E5hp': 2},
            {'E1hp': 1, 'E3hp': 2, 'E5hp': 2},
            {'E1hp': 2, 'E3hp': 2, 'E5hp': 2},
            {'E1hp': 3, 'E3hp': 2, 'E5hp': 2}
        ],
        'twoJ_max': 13,
        'u': [
            {'E1hp': 0, 'E3hp': 0, 'E5hp': 1},
            {'E1hp': 0, 'E3hp': 1, 'E5hp': 1},
            {'E1hp': 1, 'E3hp': 1, 'E5hp': 1},
            {'E1hp': 2, 'E3hp': 1, 'E5hp': 1},
            {'E1hp': 2, 'E3hp': 2, 'E5hp': 1},
            {'E1hp': 2, 'E3hp': 2, 'E5hp': 2},
            {'E1hp': 2, 'E3hp': 2, 'E5hp': 3}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/C6h-C3h#/subgroup_lattice',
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
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 3,
                'record': 'double/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n05',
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
                'covers': ['n01'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic-double/2S2-C1#',
                'symbol': '2S_2(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01', 'n04'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 6,
                'record': 'double/2C3#',
                'symbol': '2C_3'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n03', 'n04'],
                'id': 'n09',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n15',
                'order': 6,
                'record': 'magnetic-double/C6-C3#',
                'symbol': 'C_6(C_3)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n02', 'n04'],
                'id': 'n10',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n15',
                'order': 6,
                'record': 'magnetic-double/C6-C3#',
                'symbol': 'C_6(C_3)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n05', 'n06', 'n07'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n15',
                'order': 8,
                'record': 'magnetic-double/2C2h-C1v#',
                'symbol': '2C_2h(C_1v)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n05', 'n08', 'n09', 'n10'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n15',
                'order': 12,
                'record': 'magnetic-double/2C6-C3#',
                'symbol': '2C_6(C_3)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n06', 'n08'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n15',
                'order': 12,
                'record': 'magnetic-double/2S6-C3#',
                'symbol': '2S_6(C_3)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n07', 'n08'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n15',
                'order': 12,
                'record': 'double/2C3h#',
                'symbol': '2C_3h'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n11', 'n12', 'n13', 'n14'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n15',
                'order': 24,
                'record': 'magnetic-double/2C6h-C3h#',
                'symbol': '2C_6h(C_3h)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'Ap', 'multiplicity': 1}],
            'corepresentation': 'E1hp',
            'symmetrized_cube': [
                {'corepresentation': 'E1hp', 'multiplicity': 1},
                {'corepresentation': 'E3hp', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ap', 'multiplicity': 1},
                {'corepresentation': '1E1pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ap', 'multiplicity': 1}],
            'corepresentation': 'E3hp',
            'symmetrized_cube': [{'corepresentation': 'E3hp', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'Ap', 'multiplicity': 1},
                {'corepresentation': 'App', 'multiplicity': 2}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ap', 'multiplicity': 1}],
            'corepresentation': 'E5hp',
            'symmetrized_cube': [
                {'corepresentation': 'E3hp', 'multiplicity': 1},
                {'corepresentation': 'E5hp', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ap', 'multiplicity': 1},
                {'corepresentation': '1E1pp', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2C3h#/character_table/irreps',
    'vector_corepresentations': 'magnetic/C6h-C3h#/corepresentations',
    'vector_products': 'magnetic/C6h-C3h#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 12, '1,3': 4, '2,1': 6, '2,2': 8, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 2, '1,3': 14, '2,1': 12, '2,2': 8, '3,1': 14},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 6, '1,3': 16, '2,1': 2, '2,2': 8, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1hp',
            'series': {
                'axial_even': {'denominator': [1, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [1, 3, 0, 0, 0, 2, 1, 1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 4, 0, 2, 1]},
                'polar_odd': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 8, '1,3': 4, '2,1': 10, '2,2': 8, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 8, '1,3': 6, '2,1': 8, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 6, '1,2': 2, '1,3': 16, '2,1': 8, '2,2': 8, '3,1': 16},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 10, '1,3': 14, '2,1': 2, '2,2': 8, '3,1': 14},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E3hp',
            'series': {
                'axial_even': {'denominator': [1, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [1, 1, 0, 4, 0, 0, 1, 1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 2, 0, 2, 0, 0, 1, 2]},
                'polar_odd': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 12, '1,3': 4, '2,1': 6, '2,2': 8, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 2, '1,3': 14, '2,1': 12, '2,2': 8, '3,1': 14},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 6, '1,3': 16, '2,1': 2, '2,2': 8, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E5hp',
            'series': {
                'axial_even': {'denominator': [1, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [1, 3, 0, 0, 0, 2, 1, 1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 4, 0, 2, 1]},
                'polar_odd': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 12, '1,3': 4, '2,1': 6, '2,2': 8, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 2, '1,3': 14, '2,1': 12, '2,2': 8, '3,1': 14},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 6, '1,3': 16, '2,1': 2, '2,2': 8, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [1, 3, 0, 0, 0, 2, 1, 1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 4, 0, 2, 1]},
                'polar_odd': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 6, '1,2': 32, '1,3': 28, '2,1': 28, '2,2': 40, '3,1': 28},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 32, '1,3': 32, '2,1': 32, '2,2': 40, '3,1': 32},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 14, '1,2': 16, '1,3': 50, '2,1': 32, '2,2': 40, '3,1': 50},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 16, '1,2': 28, '1,3': 50, '2,1': 16, '2,2': 40, '3,1': 50},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 6], 'numerator': [2, 2, 2, 0, 2, 2, 2]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [2, 6, 4, 6, 2, 6, 4, 2]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [2, 4, 4, 8, 2, 6, 4, 2]},
                'polar_odd': {'denominator': [1, 2, 3], 'numerator': [2, 0, 4]}
            }
        }
    ]
}
