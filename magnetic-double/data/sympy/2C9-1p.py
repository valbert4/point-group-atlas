# 2C9-1p (2C_91'): data/json/2C9-1p.json as a Python dict of SymPy values.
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
        },
        {
            'ambivalent': False,
            'class': 'C9',
            'element_order': 36,
            'inverse_class': 'bC98',
            'power_map': 'bC92'
        },
        {
            'ambivalent': False,
            'class': 'bC9',
            'element_order': 36,
            'inverse_class': 'C98',
            'power_map': 'bC92'
        },
        {
            'ambivalent': False,
            'class': 'C92',
            'element_order': 36,
            'inverse_class': 'bC97',
            'power_map': 'bC94'
        },
        {
            'ambivalent': False,
            'class': 'bC92',
            'element_order': 36,
            'inverse_class': 'C97',
            'power_map': 'bC94'
        },
        {
            'ambivalent': False,
            'class': 'C3',
            'element_order': 12,
            'inverse_class': 'bC32',
            'power_map': 'C32'
        },
        {
            'ambivalent': False,
            'class': 'bC3',
            'element_order': 12,
            'inverse_class': 'C32',
            'power_map': 'C32'
        },
        {
            'ambivalent': False,
            'class': 'C94',
            'element_order': 36,
            'inverse_class': 'bC95',
            'power_map': 'C98'
        },
        {
            'ambivalent': False,
            'class': 'bC94',
            'element_order': 36,
            'inverse_class': 'C95',
            'power_map': 'C98'
        },
        {
            'ambivalent': False,
            'class': 'C95',
            'element_order': 36,
            'inverse_class': 'bC94',
            'power_map': 'C9'
        },
        {
            'ambivalent': False,
            'class': 'bC95',
            'element_order': 36,
            'inverse_class': 'C94',
            'power_map': 'C9'
        },
        {
            'ambivalent': False,
            'class': 'C32',
            'element_order': 12,
            'inverse_class': 'bC3',
            'power_map': 'C3'
        },
        {
            'ambivalent': False,
            'class': 'bC32',
            'element_order': 12,
            'inverse_class': 'C3',
            'power_map': 'C3'
        },
        {
            'ambivalent': False,
            'class': 'C97',
            'element_order': 36,
            'inverse_class': 'bC92',
            'power_map': 'bC95'
        },
        {
            'ambivalent': False,
            'class': 'bC97',
            'element_order': 36,
            'inverse_class': 'C92',
            'power_map': 'bC95'
        },
        {
            'ambivalent': False,
            'class': 'C98',
            'element_order': 36,
            'inverse_class': 'bC9',
            'power_map': 'bC97'
        },
        {
            'ambivalent': False,
            'class': 'bC98',
            'element_order': 36,
            'inverse_class': 'C9',
            'power_map': 'bC97'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A', '1E1', '1E2', '1E3', '1E4', 'A9h', '1E1h', '1E3h', '1E5h', '1E7h'],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': 'A9h',
                'couplings': [
                    {
                        'c': 'A9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'double/2C9#/clebsch_gordan/products/1/couplings/0',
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
                        'pointer': 'double/2C9#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': 'A9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E7h',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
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
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': 'A9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': 'A9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E5h',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9#/clebsch_gordan/products/28/couplings/0',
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
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': 'A9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': 'A9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3h',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': 'A9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': 'A9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': 'A9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A9h',
                'b': 'A9h',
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
            },
            {
                'a': 'A9h',
                'b': '1E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E4',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'A9h',
                'b': '1E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'A9h',
                'b': '1E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E2',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'A9h',
                'b': '1E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E1h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9#/clebsch_gordan/products/90/couplings/0',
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
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9#/clebsch_gordan/products/92/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9#/clebsch_gordan/products/94/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9#/clebsch_gordan/products/96/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E3h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9#/clebsch_gordan/products/105/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9#/clebsch_gordan/products/107/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E4',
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
                'a': '1E5h',
                'b': '1E5h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E4',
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
                'a': '1E5h',
                'b': '1E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3',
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
                'a': '1E7h',
                'b': '1E7h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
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
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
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
                Rational(-2,1),
                Rational(2,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(2,1),
                Rational(-2,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9)))
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(-1,1),
                Rational(1,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9)))
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(4,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9)))
            ]
        ],
        'classes': [
            ['E'],
            ['bE'],
            ['C9', 'C98'],
            ['bC9', 'bC98'],
            ['C92', 'C97'],
            ['bC92', 'bC97'],
            ['C3', 'C32'],
            ['bC3', 'bC32'],
            ['C94', 'C95'],
            ['bC94', 'bC95']
        ],
        'rows': [
            ['A9h', 'A9h'],
            ['1E1h', '2E1h'],
            ['1E3h', '2E3h'],
            ['1E5h', '2E5h'],
            ['1E7h', '2E7h']
        ]
    },
    'corepresentations': [
        {
            'N': 'double/2C9#/clebsch_gordan/products/81/couplings/0',
            'case': 'b',
            'irrep': 'A9h'
        },
        {'case': 'c', 'irrep': '1E1h', 'partner': '2E1h'},
        {'case': 'c', 'irrep': '1E3h', 'partner': '2E3h'},
        {'case': 'c', 'irrep': '1E5h', 'partner': '2E5h'},
        {'case': 'c', 'irrep': '1E7h', 'partner': '2E7h'}
    ],
    'fusion': {
        'corepresentations': ['A', '1E1', '1E2', '1E3', '1E4', 'A9h', '1E1h', '1E3h', '1E5h', '1E7h'],
        'products': [
            {'a': 'A', 'b': 'A9h', 'terms': [{'corepresentation': 'A9h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E1h', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E3h', 'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E5h', 'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E7h', 'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]},
            {
                'a': '1E1',
                'b': 'A9h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 2}]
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
                    {'corepresentation': '1E1h', 'multiplicity': 1},
                    {'corepresentation': '1E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1',
                'b': '1E5h',
                'terms': [
                    {'corepresentation': '1E3h', 'multiplicity': 1},
                    {'corepresentation': '1E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': 'A9h', 'multiplicity': 1},
                    {'corepresentation': '1E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2',
                'b': 'A9h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 2}]
            },
            {
                'a': '1E2',
                'b': '1E1h',
                'terms': [
                    {'corepresentation': '1E3h', 'multiplicity': 1},
                    {'corepresentation': '1E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2',
                'b': '1E3h',
                'terms': [
                    {'corepresentation': '1E1h', 'multiplicity': 1},
                    {'corepresentation': '1E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2',
                'b': '1E5h',
                'terms': [
                    {'corepresentation': 'A9h', 'multiplicity': 1},
                    {'corepresentation': '1E1h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': '1E3h', 'multiplicity': 1},
                    {'corepresentation': '1E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3',
                'b': 'A9h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 2}]
            },
            {
                'a': '1E3',
                'b': '1E1h',
                'terms': [
                    {'corepresentation': '1E5h', 'multiplicity': 1},
                    {'corepresentation': '1E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3',
                'b': '1E3h',
                'terms': [
                    {'corepresentation': 'A9h', 'multiplicity': 1},
                    {'corepresentation': '1E3h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3',
                'b': '1E5h',
                'terms': [
                    {'corepresentation': '1E1h', 'multiplicity': 1},
                    {'corepresentation': '1E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': '1E1h', 'multiplicity': 1},
                    {'corepresentation': '1E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4',
                'b': 'A9h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 2}]
            },
            {
                'a': '1E4',
                'b': '1E1h',
                'terms': [
                    {'corepresentation': 'A9h', 'multiplicity': 1},
                    {'corepresentation': '1E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4',
                'b': '1E3h',
                'terms': [
                    {'corepresentation': '1E5h', 'multiplicity': 1},
                    {'corepresentation': '1E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4',
                'b': '1E5h',
                'terms': [
                    {'corepresentation': '1E3h', 'multiplicity': 1},
                    {'corepresentation': '1E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': '1E1h', 'multiplicity': 1},
                    {'corepresentation': '1E3h', 'multiplicity': 1}
                ]
            },
            {'a': 'A9h', 'b': 'A9h', 'terms': [{'corepresentation': 'A', 'multiplicity': 4}]},
            {
                'a': 'A9h',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 2}]
            },
            {
                'a': 'A9h',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 2}]
            },
            {
                'a': 'A9h',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 2}]
            },
            {
                'a': 'A9h',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 2}]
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
                'a': '1E1h',
                'b': '1E5h',
                'terms': [
                    {'corepresentation': '1E2', 'multiplicity': 1},
                    {'corepresentation': '1E3', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1h',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': '1E3', 'multiplicity': 1},
                    {'corepresentation': '1E4', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3h',
                'b': '1E3h',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E3', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3h',
                'b': '1E5h',
                'terms': [
                    {'corepresentation': '1E1', 'multiplicity': 1},
                    {'corepresentation': '1E4', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3h',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': '1E2', 'multiplicity': 1},
                    {'corepresentation': '1E4', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5h',
                'b': '1E5h',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E4', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5h',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': '1E1', 'multiplicity': 1},
                    {'corepresentation': '1E3', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E7h',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E2', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2C9#',
        'abstract_type': 'Z_36',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/C9-1p#',
        'gap_smallgroup_id': [36, 2],
        'hermann_mauguin': "^d91'",
        'magnetic_type': 'II',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2D_infh1'"},
        'symbol': "2C_91'",
        'symmetry_number': 'rotation/C9#/group/symmetry_number'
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
                    'degree': 18
                },
                {
                    'components': [{'generator': 2, 'q': [1, 1]}, {'generator': 3, 'q': [-1, 1]}],
                    'degree': 18,
                    'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                }
            ],
            'real_form': 'pointless',
            'relation': {
                'degree': 36,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(1,1)},
                    {'exponents': [0, 2, 0], 'value': Rational(1,1)},
                    {'exponents': [18, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2C9#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'c',
                    'irrep': '1E1',
                    'module': 'double/2C9#/invariants/binary/semi_invariants/0',
                    'partner': '2E1'
                },
                {
                    'case': 'c',
                    'irrep': '2E1',
                    'module': 'double/2C9#/invariants/binary/semi_invariants/1',
                    'partner': '1E1'
                },
                {
                    'case': 'c',
                    'irrep': '1E2',
                    'module': 'double/2C9#/invariants/binary/semi_invariants/2',
                    'partner': '2E2'
                },
                {
                    'case': 'c',
                    'irrep': '2E2',
                    'module': 'double/2C9#/invariants/binary/semi_invariants/3',
                    'partner': '1E2'
                },
                {
                    'case': 'c',
                    'irrep': '1E3',
                    'module': 'double/2C9#/invariants/binary/semi_invariants/4',
                    'partner': '2E3'
                },
                {
                    'case': 'c',
                    'irrep': '2E3',
                    'module': 'double/2C9#/invariants/binary/semi_invariants/5',
                    'partner': '1E3'
                },
                {
                    'case': 'c',
                    'irrep': '1E4',
                    'module': 'double/2C9#/invariants/binary/semi_invariants/6',
                    'partner': '2E4'
                },
                {
                    'case': 'c',
                    'irrep': '2E4',
                    'module': 'double/2C9#/invariants/binary/semi_invariants/7',
                    'partner': '1E4'
                },
                {
                    'case': 'b',
                    'irrep': 'A9h',
                    'module': 'double/2C9#/invariants/binary/semi_invariants/8',
                    'pairs': [{'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 9}]
                },
                {
                    'case': 'c',
                    'irrep': '1E1h',
                    'module': 'double/2C9#/invariants/binary/semi_invariants/9',
                    'partner': '2E1h'
                },
                {
                    'case': 'c',
                    'irrep': '2E1h',
                    'module': 'double/2C9#/invariants/binary/semi_invariants/10',
                    'partner': '1E1h'
                },
                {
                    'case': 'c',
                    'irrep': '1E3h',
                    'module': 'double/2C9#/invariants/binary/semi_invariants/11',
                    'partner': '2E3h'
                },
                {
                    'case': 'c',
                    'irrep': '2E3h',
                    'module': 'double/2C9#/invariants/binary/semi_invariants/12',
                    'partner': '1E3h'
                },
                {
                    'case': 'c',
                    'irrep': '1E5h',
                    'module': 'double/2C9#/invariants/binary/semi_invariants/13',
                    'partner': '2E5h'
                },
                {
                    'case': 'c',
                    'irrep': '2E5h',
                    'module': 'double/2C9#/invariants/binary/semi_invariants/14',
                    'partner': '1E5h'
                },
                {
                    'case': 'c',
                    'irrep': '1E7h',
                    'module': 'double/2C9#/invariants/binary/semi_invariants/15',
                    'partner': '2E7h'
                },
                {
                    'case': 'c',
                    'irrep': '2E7h',
                    'module': 'double/2C9#/invariants/binary/semi_invariants/16',
                    'partner': '1E7h'
                }
            ]
        },
        'molien': 'double/2C9#/invariants/molien',
        'two_vectors': 'magnetic/C9-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/C9-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2C9-1p.json.gz',
        'levels': [
            {
                'case': 'b',
                'dimension': 2,
                'kramers': True,
                'level': 'A9h',
                'operators': {
                    'even': [{'corepresentation': 'A', 'multiplicity': 1}],
                    'odd': [{'corepresentation': 'A', 'multiplicity': 3}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [3, 3, 3, 3, 3]},
                    'magnetic-toroidal': {'count': [3, 3, 3, 3, 3]}
                },
                'series': {
                    'electric': {'denominator': [1, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 9], 'numerator': [3, 0, 0, 0, 0, 0, 0, 0, 0, 3]},
                    'magnetic-toroidal': {'denominator': [1, 9], 'numerator': [3, 0, 0, 0, 0, 0, 0, 0, 0, 3]}
                }
            },
            {
                'blocks': ['1E1h', '2E1h'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': '1E1h',
                'operators': {
                    'even': [{'corepresentation': 'A', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': '1E1', 'multiplicity': 1}
                    ]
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
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [1, 3, 3, 3, 3]},
                    'magnetic-toroidal': {'count': [1, 3, 3, 3, 3]}
                },
                'series': {
                    'electric': {'denominator': [1, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 9], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 2, 1]},
                    'magnetic-toroidal': {'denominator': [1, 9], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 2, 1]}
                }
            },
            {
                'blocks': ['1E3h', '2E3h'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': '1E3h',
                'operators': {
                    'even': [{'corepresentation': 'A', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': '1E3', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [1, 1, 1, 3, 3]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 3, 3]}
                },
                'series': {
                    'electric': {'denominator': [1, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 3], 'numerator': [1, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 3], 'numerator': [1, 0, 0, 1]}
                }
            },
            {
                'blocks': ['1E5h', '2E5h'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': '1E5h',
                'operators': {
                    'even': [{'corepresentation': 'A', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': '1E4', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [1, 1, 1, 1, 3]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 3]}
                },
                'series': {
                    'electric': {'denominator': [1, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 9], 'numerator': [1, 0, 0, 0, 2, 2, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 9], 'numerator': [1, 0, 0, 0, 2, 2, 0, 0, 0, 1]}
                }
            },
            {
                'blocks': ['1E7h', '2E7h'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': '1E7h',
                'operators': {
                    'even': [{'corepresentation': 'A', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': '1E2', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [1, 1, 3, 3, 3]},
                    'magnetic-toroidal': {'count': [1, 1, 3, 3, 3]}
                },
                'series': {
                    'electric': {'denominator': [1, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 9], 'numerator': [1, 0, 2, 0, 0, 0, 0, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 9], 'numerator': [1, 0, 2, 0, 0, 0, 0, 2, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'even': [{'corepresentation': 'A', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': '1E1', 'multiplicity': 1}
                    ]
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
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [1, 3, 3, 3, 3]},
                    'magnetic-toroidal': {'count': [1, 3, 3, 3, 3]}
                },
                'series': {
                    'electric': {'denominator': [1, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 9], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 2, 1]},
                    'magnetic-toroidal': {'denominator': [1, 9], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 2, 1]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A', 'multiplicity': 2},
                        {'corepresentation': '1E1', 'multiplicity': 1},
                        {'corepresentation': '1E2', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A', 'multiplicity': 2},
                        {'corepresentation': '1E1', 'multiplicity': 2},
                        {'corepresentation': '1E2', 'multiplicity': 1},
                        {'corepresentation': '1E3', 'multiplicity': 1}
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
                    'electric': {'count': [2, 4, 6, 6, 6]},
                    'electric-toroidal': {'count': [2, 4, 6, 6, 6]},
                    'magnetic': {'count': [2, 6, 8, 10, 10]},
                    'magnetic-toroidal': {'count': [2, 6, 8, 10, 10]}
                },
                'series': {
                    'electric': {'denominator': [1, 9], 'numerator': [2, 2, 2, 0, 0, 0, 0, 2, 2, 2]},
                    'electric-toroidal': {'denominator': [1, 9], 'numerator': [2, 2, 2, 0, 0, 0, 0, 2, 2, 2]},
                    'magnetic': {'denominator': [1, 9], 'numerator': [2, 4, 2, 2, 0, 0, 2, 2, 4, 2]},
                    'magnetic-toroidal': {'denominator': [1, 9], 'numerator': [2, 4, 2, 2, 0, 0, 2, 2, 4, 2]}
                }
            }
        ]
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'spin_orbitals': 'double/2C9#/spin_orbitals',
    'subduction_corepresentations': {
        'g': [
            {'1E1h': 1, '1E3h': 0, '1E5h': 0, '1E7h': 0, 'A9h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 0, '1E7h': 0, 'A9h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 0, 'A9h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1, 'A9h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1, 'A9h': 1},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 2, 'A9h': 1},
            {'1E1h': 1, '1E3h': 1, '1E5h': 2, '1E7h': 2, 'A9h': 1}
        ],
        'twoJ_max': 13,
        'u': [
            {'1E1h': 1, '1E3h': 0, '1E5h': 0, '1E7h': 0, 'A9h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 0, '1E7h': 0, 'A9h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 0, 'A9h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1, 'A9h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1, 'A9h': 1},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 2, 'A9h': 1},
            {'1E1h': 1, '1E3h': 1, '1E5h': 2, '1E7h': 2, 'A9h': 1}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/C9-1p#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n08',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n08',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n08',
                'order': 3,
                'record': 'double/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n03',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n08',
                'order': 4,
                'record': 'magnetic-double/2C1-1p#',
                'symbol': "2C_11'"
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n01', 'n02'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n08',
                'order': 6,
                'record': 'double/2C3#',
                'symbol': '2C_3'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n02'],
                'id': 'n05',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n08',
                'order': 9,
                'record': 'double/C9#',
                'symbol': 'C_9'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n03', 'n04'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n08',
                'order': 12,
                'record': 'magnetic-double/2C3-1p#',
                'symbol': "2C_31'"
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n04', 'n05'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n08',
                'order': 18,
                'record': 'double/2C9#',
                'symbol': '2C_9'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n06', 'n07'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n08',
                'order': 36,
                'record': 'magnetic-double/2C9-1p#',
                'symbol': "2C_91'"
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': 'A9h',
            'symmetrized_cube': [{'corepresentation': 'A9h', 'multiplicity': 2}],
            'symmetrized_square': [{'corepresentation': 'A', 'multiplicity': 3}]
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
                {'corepresentation': 'A9h', 'multiplicity': 1},
                {'corepresentation': '1E3h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E3', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1E5h',
            'symmetrized_cube': [
                {'corepresentation': '1E3h', 'multiplicity': 1},
                {'corepresentation': '1E5h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E4', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1E7h',
            'symmetrized_cube': [
                {'corepresentation': '1E3h', 'multiplicity': 1},
                {'corepresentation': '1E7h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E2', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2C9#/character_table/irreps',
    'vector_corepresentations': 'magnetic/C9-1p#/corepresentations',
    'vector_products': 'magnetic/C9-1p#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 9, '1,2': 12, '1,3': 18, '2,1': 4, '2,2': 8, '3,1': 18},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 9, '1,2': 4, '1,3': 18, '2,1': 12, '2,2': 8, '3,1': 18},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A9h',
            'series': {
                'axial_even': {'denominator': [1, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 6, 2, 0, 0, 0, 0, 0, 0, 0, 1, 3]
                },
                'polar_even': {'denominator': [1, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 6, 2, 0, 0, 0, 0, 0, 0, 0, 1, 3]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 7, '1,2': 12, '1,3': 16, '2,1': 4, '2,2': 8, '3,1': 16},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 4, '1,3': 16, '2,1': 12, '2,2': 8, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1h',
            'series': {
                'axial_even': {'denominator': [1, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 2, 1, 1]
                },
                'polar_even': {'denominator': [1, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 2, 1, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 6, '1,3': 10, '2,1': 4, '2,2': 8, '3,1': 10},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 6, '1,3': 6, '2,1': 6, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 6, '1,3': 6, '2,1': 6, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 10, '2,1': 6, '2,2': 8, '3,1': 10},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E3h',
            'series': {
                'axial_even': {'denominator': [1, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 1, 0, 2, 0, 0, 0, 2, 0, 2, 2, 0, 0, 2, 0, 2, 0, 0, 1, 1]
                },
                'polar_even': {'denominator': [1, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 1, 0, 2, 0, 0, 0, 2, 0, 2, 2, 0, 0, 2, 0, 2, 0, 0, 1, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 8, '3,1': 8},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 8, '3,1': 8},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E5h',
            'series': {
                'axial_even': {'denominator': [1, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 1, 0, 0, 0, 4, 0, 0, 0, 2, 2, 0, 0, 2, 0, 2, 0, 0, 1, 1]
                },
                'polar_even': {'denominator': [1, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 1, 0, 0, 0, 4, 0, 0, 0, 2, 2, 0, 0, 2, 0, 2, 0, 0, 1, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 5, '1,2': 8, '1,3': 14, '2,1': 4, '2,2': 8, '3,1': 14},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 8, '1,3': 6, '2,1': 8, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 8, '1,3': 6, '2,1': 8, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 4, '1,3': 14, '2,1': 8, '2,2': 8, '3,1': 14},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E7h',
            'series': {
                'axial_even': {'denominator': [1, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 1, 0, 2, 0, 0, 0, 2, 0, 2, 2, 2, 0, 0, 0, 0, 0, 2, 1, 1]
                },
                'polar_even': {'denominator': [1, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 1, 0, 2, 0, 0, 0, 2, 0, 2, 2, 2, 0, 0, 0, 0, 0, 2, 1, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 7, '1,2': 12, '1,3': 16, '2,1': 4, '2,2': 8, '3,1': 16},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 4, '1,3': 16, '2,1': 12, '2,2': 8, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 2, 1, 1]
                },
                'polar_even': {'denominator': [1, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 2, 1, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 16, '1,2': 30, '1,3': 44, '2,1': 20, '2,2': 38, '3,1': 44},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 30, '1,3': 30, '2,1': 30, '2,2': 38, '3,1': 30},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 12, '1,2': 30, '1,3': 30, '2,1': 30, '2,2': 38, '3,1': 30},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 16, '1,2': 20, '1,3': 44, '2,1': 30, '2,2': 38, '3,1': 44},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 9], 'numerator': [2, 2, 2, 0, 0, 0, 0, 2, 2, 2]},
                'axial_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [2, 6, 4, 4, 0, 0, 0, 4, 4, 8, 6, 6, 2, 2, 0, 2, 2, 6, 4, 2]
                },
                'polar_even': {'denominator': [1, 2, 9], 'numerator': [2, 2, 2, 0, 0, 0, 0, 2, 2, 2]},
                'polar_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [2, 6, 4, 4, 0, 0, 0, 4, 4, 8, 6, 6, 2, 2, 0, 2, 2, 6, 4, 2]
                }
            }
        }
    ]
}
