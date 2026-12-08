# 2S22-C11 (2S_22(C_11)): data/json/2S22-C11.json as a Python dict of SymPy values.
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
        },
        {
            'ambivalent': False,
            'class': 'S22',
            'element_order': 44,
            'inverse_class': 'bS2221',
            'power_map': 'C11'
        },
        {
            'ambivalent': False,
            'class': 'bS22',
            'element_order': 44,
            'inverse_class': 'S2221',
            'power_map': 'C11'
        },
        {
            'ambivalent': False,
            'class': 'S223',
            'element_order': 44,
            'inverse_class': 'bS2219',
            'power_map': 'C113'
        },
        {
            'ambivalent': False,
            'class': 'bS223',
            'element_order': 44,
            'inverse_class': 'S2219',
            'power_map': 'C113'
        },
        {
            'ambivalent': False,
            'class': 'S225',
            'element_order': 44,
            'inverse_class': 'bS2217',
            'power_map': 'C115'
        },
        {
            'ambivalent': False,
            'class': 'bS225',
            'element_order': 44,
            'inverse_class': 'S2217',
            'power_map': 'C115'
        },
        {
            'ambivalent': False,
            'class': 'S227',
            'element_order': 44,
            'inverse_class': 'bS2215',
            'power_map': 'bC117'
        },
        {
            'ambivalent': False,
            'class': 'bS227',
            'element_order': 44,
            'inverse_class': 'S2215',
            'power_map': 'bC117'
        },
        {
            'ambivalent': False,
            'class': 'S229',
            'element_order': 44,
            'inverse_class': 'bS2213',
            'power_map': 'bC119'
        },
        {
            'ambivalent': False,
            'class': 'bS229',
            'element_order': 44,
            'inverse_class': 'S2213',
            'power_map': 'bC119'
        },
        {
            'ambivalent': False,
            'class': 'S2213',
            'element_order': 44,
            'inverse_class': 'bS229',
            'power_map': 'bC112'
        },
        {
            'ambivalent': False,
            'class': 'bS2213',
            'element_order': 44,
            'inverse_class': 'S229',
            'power_map': 'bC112'
        },
        {
            'ambivalent': False,
            'class': 'S2215',
            'element_order': 44,
            'inverse_class': 'bS227',
            'power_map': 'bC114'
        },
        {
            'ambivalent': False,
            'class': 'bS2215',
            'element_order': 44,
            'inverse_class': 'S227',
            'power_map': 'bC114'
        },
        {
            'ambivalent': False,
            'class': 'S2217',
            'element_order': 44,
            'inverse_class': 'bS225',
            'power_map': 'C116'
        },
        {
            'ambivalent': False,
            'class': 'bS2217',
            'element_order': 44,
            'inverse_class': 'S225',
            'power_map': 'C116'
        },
        {
            'ambivalent': False,
            'class': 'S2219',
            'element_order': 44,
            'inverse_class': 'bS223',
            'power_map': 'C118'
        },
        {
            'ambivalent': False,
            'class': 'bS2219',
            'element_order': 44,
            'inverse_class': 'S223',
            'power_map': 'C118'
        },
        {
            'ambivalent': False,
            'class': 'S2221',
            'element_order': 44,
            'inverse_class': 'bS22',
            'power_map': 'C1110'
        },
        {
            'ambivalent': False,
            'class': 'bS2221',
            'element_order': 44,
            'inverse_class': 'S22',
            'power_map': 'C1110'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A', '1E1', '1E2', '1E3', '1E4', '1E5', 'A11h', '1E1h', '1E3h', '1E5h', '1E7h', '1E9h'],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': 'A11h',
                'couplings': [
                    {
                        'c': 'A11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'double/2C11#/clebsch_gordan/products/1/couplings/0',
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
                        'pointer': 'double/2C11#/clebsch_gordan/products/3/couplings/0',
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
                        'pointer': 'double/2C11#/clebsch_gordan/products/5/couplings/0',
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
                        'pointer': 'double/2C11#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': 'A11h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E9h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E9h',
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
                        'pointer': 'double/2C11#/clebsch_gordan/products/12/couplings/0',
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
                        'pointer': 'double/2C11#/clebsch_gordan/products/14/couplings/0',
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
                        'pointer': 'double/2C11#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': 'A11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E7h',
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
                'b': 'A11h',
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
                        'pointer': 'double/2C11#/clebsch_gordan/products/34/couplings/0',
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
                        'pointer': 'double/2C11#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E5h',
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
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': 'A11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3h',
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
                'b': '1E9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E9h',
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
                'b': 'A11h',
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
                        'pointer': 'double/2C11#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E3h',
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
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': 'A11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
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
                        'c': '1E9h',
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
                'b': '1E9h',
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
                'a': '1E4',
                'b': 'A11h',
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
                'a': '1E4',
                'b': '1E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/78/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': 'A11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/80/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E5h',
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
                        'c': '1E9h',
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
                'b': '1E9h',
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
                'a': '1E5',
                'b': 'A11h',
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
                'a': '1E5',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': 'A11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/100/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E9h',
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
                'a': '1E5',
                'b': '1E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E9h',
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
                'a': '1E5',
                'b': '1E5h',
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
                'a': '1E5',
                'b': '1E7h',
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
                'a': '1E5',
                'b': '1E9h',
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
                'a': 'A11h',
                'b': 'A11h',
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
                'a': 'A11h',
                'b': '1E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E5',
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
                'a': 'A11h',
                'b': '1E3h',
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
                'a': 'A11h',
                'b': '1E5h',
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
                'a': 'A11h',
                'b': '1E7h',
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
                'a': 'A11h',
                'b': '1E9h',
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
                        'pointer': 'double/2C11#/clebsch_gordan/products/132/couplings/0',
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
                        'pointer': 'double/2C11#/clebsch_gordan/products/134/couplings/0',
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
                        'pointer': 'double/2C11#/clebsch_gordan/products/136/couplings/0',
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
                        'pointer': 'double/2C11#/clebsch_gordan/products/138/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/140/couplings/0',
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
                        'pointer': 'double/2C11#/clebsch_gordan/products/151/couplings/0',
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
                        'pointer': 'double/2C11#/clebsch_gordan/products/153/couplings/0',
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
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/155/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E9h',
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
                        'N': Rational(1,1),
                        'c': '1E5',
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
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/166/couplings/0',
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
                        'c': '1E5',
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
                'b': '1E9h',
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
                'a': '1E7h',
                'b': '1E9h',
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
                'a': '1E9h',
                'b': '1E9h',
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
                Rational(-2,1),
                Rational(-2,1),
                Rational(2,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)))
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11)))
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)))
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11)))
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)))
            ]
        ],
        'classes': [
            ['E'],
            ['bE'],
            ['C11', 'C1110'],
            ['bC11', 'bC1110'],
            ['C112', 'C119'],
            ['bC112', 'bC119'],
            ['C113', 'C118'],
            ['bC113', 'bC118'],
            ['C114', 'C117'],
            ['bC114', 'bC117'],
            ['C115', 'C116'],
            ['bC115', 'bC116']
        ],
        'rows': [
            ['A11h', 'A11h'],
            ['1E1h', '2E1h'],
            ['1E3h', '2E3h'],
            ['1E5h', '2E5h'],
            ['1E7h', '2E7h'],
            ['1E9h', '2E9h']
        ]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'b',
            'indicator': -1,
            'irrep': 'A11h'
        },
        {'case': 'c', 'indicator': 0, 'irrep': '1E1h', 'partner': '2E1h'},
        {'case': 'c', 'indicator': 0, 'irrep': '1E3h', 'partner': '2E3h'},
        {'case': 'c', 'indicator': 0, 'irrep': '1E5h', 'partner': '2E5h'},
        {'case': 'c', 'indicator': 0, 'irrep': '1E7h', 'partner': '2E7h'},
        {'case': 'c', 'indicator': 0, 'irrep': '1E9h', 'partner': '2E9h'}
    ],
    'frame': 'magnetic/S22-C11#/frame',
    'fusion': {
        'corepresentations': ['A', '1E1', '1E2', '1E3', '1E4', '1E5', 'A11h', '1E1h', '1E3h', '1E5h', '1E7h', '1E9h'],
        'products': [
            {'a': 'A', 'b': 'A11h', 'terms': [{'corepresentation': 'A11h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E1h', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E3h', 'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E5h', 'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E7h', 'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E9h', 'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]},
            {
                'a': '1E1',
                'b': 'A11h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 2}]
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
                    {'corepresentation': '1E5h', 'multiplicity': 1},
                    {'corepresentation': '1E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1',
                'b': '1E9h',
                'terms': [
                    {'corepresentation': 'A11h', 'multiplicity': 1},
                    {'corepresentation': '1E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2',
                'b': 'A11h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 2}]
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
                    {'corepresentation': '1E1h', 'multiplicity': 1},
                    {'corepresentation': '1E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': 'A11h', 'multiplicity': 1},
                    {'corepresentation': '1E3h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2',
                'b': '1E9h',
                'terms': [
                    {'corepresentation': '1E5h', 'multiplicity': 1},
                    {'corepresentation': '1E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3',
                'b': 'A11h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 2}]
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
                    {'corepresentation': '1E3h', 'multiplicity': 1},
                    {'corepresentation': '1E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3',
                'b': '1E5h',
                'terms': [
                    {'corepresentation': 'A11h', 'multiplicity': 1},
                    {'corepresentation': '1E1h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': '1E1h', 'multiplicity': 1},
                    {'corepresentation': '1E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3',
                'b': '1E9h',
                'terms': [
                    {'corepresentation': '1E3h', 'multiplicity': 1},
                    {'corepresentation': '1E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4',
                'b': 'A11h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 2}]
            },
            {
                'a': '1E4',
                'b': '1E1h',
                'terms': [
                    {'corepresentation': '1E7h', 'multiplicity': 1},
                    {'corepresentation': '1E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4',
                'b': '1E3h',
                'terms': [
                    {'corepresentation': 'A11h', 'multiplicity': 1},
                    {'corepresentation': '1E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4',
                'b': '1E5h',
                'terms': [
                    {'corepresentation': '1E3h', 'multiplicity': 1},
                    {'corepresentation': '1E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': '1E1h', 'multiplicity': 1},
                    {'corepresentation': '1E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4',
                'b': '1E9h',
                'terms': [
                    {'corepresentation': '1E1h', 'multiplicity': 1},
                    {'corepresentation': '1E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5',
                'b': 'A11h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 2}]
            },
            {
                'a': '1E5',
                'b': '1E1h',
                'terms': [
                    {'corepresentation': 'A11h', 'multiplicity': 1},
                    {'corepresentation': '1E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5',
                'b': '1E3h',
                'terms': [
                    {'corepresentation': '1E7h', 'multiplicity': 1},
                    {'corepresentation': '1E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5',
                'b': '1E5h',
                'terms': [
                    {'corepresentation': '1E5h', 'multiplicity': 1},
                    {'corepresentation': '1E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': '1E3h', 'multiplicity': 1},
                    {'corepresentation': '1E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5',
                'b': '1E9h',
                'terms': [
                    {'corepresentation': '1E1h', 'multiplicity': 1},
                    {'corepresentation': '1E3h', 'multiplicity': 1}
                ]
            },
            {'a': 'A11h', 'b': 'A11h', 'terms': [{'corepresentation': 'A', 'multiplicity': 4}]},
            {
                'a': 'A11h',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 2}]
            },
            {
                'a': 'A11h',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 2}]
            },
            {
                'a': 'A11h',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 2}]
            },
            {
                'a': 'A11h',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 2}]
            },
            {
                'a': 'A11h',
                'b': '1E9h',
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
                'a': '1E1h',
                'b': '1E9h',
                'terms': [
                    {'corepresentation': '1E4', 'multiplicity': 1},
                    {'corepresentation': '1E5', 'multiplicity': 1}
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
                    {'corepresentation': '1E5', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3h',
                'b': '1E9h',
                'terms': [
                    {'corepresentation': '1E3', 'multiplicity': 1},
                    {'corepresentation': '1E5', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5h',
                'b': '1E5h',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E5', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5h',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': '1E1', 'multiplicity': 1},
                    {'corepresentation': '1E5', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5h',
                'b': '1E9h',
                'terms': [
                    {'corepresentation': '1E2', 'multiplicity': 1},
                    {'corepresentation': '1E4', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E7h',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E4', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E7h',
                'b': '1E9h',
                'terms': [
                    {'corepresentation': '1E1', 'multiplicity': 1},
                    {'corepresentation': '1E3', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E9h',
                'b': '1E9h',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E2', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2S22#',
        'H': 'double/2C11#',
        'abstract_type': 'Z_44',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/S22-C11#',
        'gap_smallgroup_id': [44, 2],
        'hermann_mauguin': "^d-11'",
        'magnetic_type': 'III',
        'node': 'n06',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2D_infh1'"},
        'symbol': '2S_22(C_11)',
        'symmetry_number': 'rotation/S22#/group/symmetry_number'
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
                    'degree': 22
                },
                {
                    'components': [{'generator': 2, 'q': [1, 1]}, {'generator': 3, 'q': [-1, 1]}],
                    'degree': 22,
                    'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                }
            ],
            'real_form': 'pointless',
            'relation': {
                'degree': 44,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(1,1)},
                    {'exponents': [0, 2, 0], 'value': Rational(1,1)},
                    {'exponents': [22, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2C11#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'c',
                    'irrep': '1E1',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/0',
                    'partner': '2E1'
                },
                {
                    'case': 'c',
                    'irrep': '2E1',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/1',
                    'partner': '1E1'
                },
                {
                    'case': 'c',
                    'irrep': '1E2',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/2',
                    'partner': '2E2'
                },
                {
                    'case': 'c',
                    'irrep': '2E2',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/3',
                    'partner': '1E2'
                },
                {
                    'case': 'c',
                    'irrep': '1E3',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/4',
                    'partner': '2E3'
                },
                {
                    'case': 'c',
                    'irrep': '2E3',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/5',
                    'partner': '1E3'
                },
                {
                    'case': 'c',
                    'irrep': '1E4',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/6',
                    'partner': '2E4'
                },
                {
                    'case': 'c',
                    'irrep': '2E4',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/7',
                    'partner': '1E4'
                },
                {
                    'case': 'c',
                    'irrep': '1E5',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/8',
                    'partner': '2E5'
                },
                {
                    'case': 'c',
                    'irrep': '2E5',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/9',
                    'partner': '1E5'
                },
                {
                    'case': 'b',
                    'irrep': 'A11h',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/10',
                    'pairs': [{'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 11}]
                },
                {
                    'case': 'c',
                    'irrep': '1E1h',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/11',
                    'partner': '2E1h'
                },
                {
                    'case': 'c',
                    'irrep': '2E1h',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/12',
                    'partner': '1E1h'
                },
                {
                    'case': 'c',
                    'irrep': '1E3h',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/13',
                    'partner': '2E3h'
                },
                {
                    'case': 'c',
                    'irrep': '2E3h',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/14',
                    'partner': '1E3h'
                },
                {
                    'case': 'c',
                    'irrep': '1E5h',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/15',
                    'partner': '2E5h'
                },
                {
                    'case': 'c',
                    'irrep': '2E5h',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/16',
                    'partner': '1E5h'
                },
                {
                    'case': 'c',
                    'irrep': '1E7h',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/17',
                    'partner': '2E7h'
                },
                {
                    'case': 'c',
                    'irrep': '2E7h',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/18',
                    'partner': '1E7h'
                },
                {
                    'case': 'c',
                    'irrep': '1E9h',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/19',
                    'partner': '2E9h'
                },
                {
                    'case': 'c',
                    'irrep': '2E9h',
                    'module': 'double/2C11#/invariants/binary/semi_invariants/20',
                    'partner': '1E9h'
                }
            ]
        },
        'molien': {
            'irreps': 'double/2C11#/invariants/molien/irreps',
            'levels': [
                {
                    'case': 'b',
                    'corepresentation': 'A11h',
                    'dim': 2,
                    'hilbert_series': 'double/2C11#/invariants/molien/levels/0/hilbert_series',
                    'members': ['A11h', 'A11h']
                },
                {
                    'case': 'c',
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'hilbert_series': 'double/2C11#/invariants/molien/levels/1/hilbert_series',
                    'members': ['1E1h', '2E1h']
                },
                {
                    'case': 'c',
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'hilbert_series': 'double/2C11#/invariants/molien/levels/2/hilbert_series',
                    'members': ['1E3h', '2E3h']
                },
                {
                    'case': 'c',
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'hilbert_series': 'double/2C11#/invariants/molien/levels/3/hilbert_series',
                    'members': ['1E5h', '2E5h']
                },
                {
                    'case': 'c',
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'hilbert_series': 'double/2C11#/invariants/molien/levels/4/hilbert_series',
                    'members': ['1E7h', '2E7h']
                },
                {
                    'case': 'c',
                    'corepresentation': '1E9h',
                    'dim': 2,
                    'hilbert_series': 'double/2C11#/invariants/molien/levels/5/hilbert_series',
                    'members': ['1E9h', '2E9h']
                }
            ]
        },
        'two_vectors': 'magnetic/S22-C11#/invariants/two_vectors',
        'vector_pairs': 'magnetic/S22-C11#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2S22-C11.json.gz',
        'levels': [
            {
                'case': 'b',
                'dimension': 2,
                'kramers': True,
                'level': 'A11h',
                'operators': {
                    'terms': [{'irrep': 'Ag', 'multiplicity': 1}, {'irrep': 'Au', 'multiplicity': 3}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 1,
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
                    'electric': {'count': [1, 3, 1, 3, 1]},
                    'electric-toroidal': {'count': [3, 1, 3, 1, 3]},
                    'magnetic': {'count': [1, 3, 1, 3, 1]},
                    'magnetic-toroidal': {'count': [3, 1, 3, 1, 3]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 22],
                        'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 22],
                        'numerator': [3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 6, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 22],
                        'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 22],
                        'numerator': [3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 6, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1]
                    }
                }
            },
            {
                'blocks': ['1E1h', '2E1h'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': '1E1h',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 1},
                        {'irrep': '1E1u', 'multiplicity': 1}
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
                    'electric': {'count': [1, 3, 1, 3, 1]},
                    'electric-toroidal': {'count': [1, 1, 3, 1, 3]},
                    'magnetic': {'count': [1, 3, 1, 3, 1]},
                    'magnetic-toroidal': {'count': [1, 1, 3, 1, 3]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 22],
                        'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 22],
                        'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1]
                    }
                }
            },
            {
                'blocks': ['1E3h', '2E3h'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': '1E3h',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 1},
                        {'irrep': '1E3u', 'multiplicity': 1}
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
                    'electric': {'count': [1, 1, 1, 3, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 3]},
                    'magnetic': {'count': [1, 1, 1, 3, 1]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 3]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 0, 2, 0, 0, 0, 0, 0, 2, 0, 2, 2, 0, 0, 2, 0, 0, 0, 2, 0, 0, 1, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 0, 0, 2, 0, 0, 0, 2, 0, 0, 2, 2, 0, 2, 0, 0, 0, 0, 0, 2, 0, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 0, 2, 0, 0, 0, 0, 0, 2, 0, 2, 2, 0, 0, 2, 0, 0, 0, 2, 0, 0, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 0, 0, 2, 0, 0, 0, 2, 0, 0, 2, 2, 0, 2, 0, 0, 0, 0, 0, 2, 0, 1, 1]
                    }
                }
            },
            {
                'blocks': ['1E5h', '2E5h'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': '1E5h',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 1},
                        {'irrep': '1E5u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [0, 2],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 0, 0, 0, 2, 0, 2, 0, 0, 0, 2, 2, 0, 0, 0, 0, 4, 0, 0, 0, 0, 1, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 0, 0, 0, 0, 4, 0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 0, 2, 0, 0, 0, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 0, 0, 0, 2, 0, 2, 0, 0, 0, 2, 2, 0, 0, 0, 0, 4, 0, 0, 0, 0, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 0, 0, 0, 0, 4, 0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 0, 2, 0, 0, 0, 1, 1]
                    }
                }
            },
            {
                'blocks': ['1E7h', '2E7h'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': '1E7h',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 1},
                        {'irrep': '1E4u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [0, 2],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 3]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 3]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 0, 0, 0, 2, 0, 2, 0, 0, 0, 2, 2, 0, 0, 2, 0, 0, 0, 2, 0, 0, 1, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 0, 0, 2, 0, 0, 0, 2, 0, 0, 2, 2, 0, 0, 0, 2, 0, 2, 0, 0, 0, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 0, 0, 0, 2, 0, 2, 0, 0, 0, 2, 2, 0, 0, 2, 0, 0, 0, 2, 0, 0, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 0, 0, 2, 0, 0, 0, 2, 0, 0, 2, 2, 0, 0, 0, 2, 0, 2, 0, 0, 0, 1, 1]
                    }
                }
            },
            {
                'blocks': ['1E9h', '2E9h'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': '1E9h',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 1},
                        {'irrep': '1E2u', 'multiplicity': 1}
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
                    'electric': {'count': [1, 1, 1, 3, 1]},
                    'electric-toroidal': {'count': [1, 1, 3, 1, 3]},
                    'magnetic': {'count': [1, 1, 1, 3, 1]},
                    'magnetic-toroidal': {'count': [1, 1, 3, 1, 3]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 0, 2, 0, 0, 0, 0, 0, 2, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 2, 0, 0, 0, 0, 0, 2, 0, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 0, 2, 0, 0, 0, 0, 0, 2, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 2, 0, 0, 0, 0, 0, 2, 0, 1, 1]
                    }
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
                        {'irrep': '1E1u', 'multiplicity': 1}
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
                    'electric': {'count': [1, 3, 1, 3, 1]},
                    'electric-toroidal': {'count': [1, 1, 3, 1, 3]},
                    'magnetic': {'count': [1, 3, 1, 3, 1]},
                    'magnetic-toroidal': {'count': [1, 1, 3, 1, 3]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 22],
                        'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 22],
                        'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 22],
                        'numerator': [1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1]
                    }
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
                        {'irrep': '1E1u', 'multiplicity': 2},
                        {'irrep': '1E2u', 'multiplicity': 1},
                        {'irrep': '1E3u', 'multiplicity': 1}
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
                    'electric': {'count': [2, 6, 6, 10, 6]},
                    'electric-toroidal': {'count': [2, 4, 8, 6, 10]},
                    'magnetic': {'count': [2, 6, 6, 10, 6]},
                    'magnetic-toroidal': {'count': [2, 4, 8, 6, 10]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 22],
                        'numerator': [2, 6, 4, 4, 0, 0, 0, 0, 0, 4, 4, 8, 6, 6, 2, 2, 0, 0, 0, 2, 2, 6, 4, 2]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 22],
                        'numerator': [2, 4, 6, 2, 2, 0, 0, 0, 2, 2, 6, 6, 8, 4, 4, 0, 0, 0, 0, 0, 4, 4, 6, 2]
                    },
                    'magnetic': {
                        'denominator': [2, 22],
                        'numerator': [2, 6, 4, 4, 0, 0, 0, 0, 0, 4, 4, 8, 6, 6, 2, 2, 0, 0, 0, 2, 2, 6, 4, 2]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 22],
                        'numerator': [2, 4, 6, 2, 2, 0, 0, 0, 2, 2, 6, 6, 8, 4, 4, 0, 0, 0, 0, 0, 4, 4, 6, 2]
                    }
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': 'A11h',
            'terms': [{'irrep': 'Ag', 'multiplicity': 1}, {'irrep': 'Au', 'multiplicity': 3}]
        },
        {
            'corepresentation': '1E1h',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'irrep': 'Au', 'multiplicity': 1},
                {'irrep': '1E1u', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': '1E3h',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'irrep': 'Au', 'multiplicity': 1},
                {'irrep': '1E3u', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': '1E5h',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'irrep': 'Au', 'multiplicity': 1},
                {'irrep': '1E5u', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': '1E7h',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'irrep': 'Au', 'multiplicity': 1},
                {'irrep': '1E4u', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': '1E9h',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'irrep': 'Au', 'multiplicity': 1},
                {'irrep': '1E2u', 'multiplicity': 1}
            ]
        }
    ],
    'monomorphism': {
        'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]
    },
    'representative': 22,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C11', 'elements': [2], 'sign': 1},
        {'class': 'bC11', 'elements': [3], 'sign': 1},
        {'class': 'C112', 'elements': [4], 'sign': 1},
        {'class': 'bC112', 'elements': [5], 'sign': 1},
        {'class': 'C113', 'elements': [6], 'sign': 1},
        {'class': 'bC113', 'elements': [7], 'sign': 1},
        {'class': 'C114', 'elements': [8], 'sign': 1},
        {'class': 'bC114', 'elements': [9], 'sign': 1},
        {'class': 'C115', 'elements': [10], 'sign': 1},
        {'class': 'bC115', 'elements': [11], 'sign': 1},
        {'class': 'C116', 'elements': [12], 'sign': 1},
        {'class': 'bC116', 'elements': [13], 'sign': 1},
        {'class': 'C117', 'elements': [14], 'sign': 1},
        {'class': 'bC117', 'elements': [15], 'sign': 1},
        {'class': 'C118', 'elements': [16], 'sign': 1},
        {'class': 'bC118', 'elements': [17], 'sign': 1},
        {'class': 'C119', 'elements': [18], 'sign': 1},
        {'class': 'bC119', 'elements': [19], 'sign': 1},
        {'class': 'C1110', 'elements': [20], 'sign': 1},
        {'class': 'bC1110', 'elements': [21], 'sign': 1},
        {'class': 'i', 'elements': [22], 'sign': -1},
        {'class': 'bi', 'elements': [23], 'sign': -1},
        {'class': 'S22', 'elements': [24], 'sign': -1},
        {'class': 'bS22', 'elements': [25], 'sign': -1},
        {'class': 'S223', 'elements': [26], 'sign': -1},
        {'class': 'bS223', 'elements': [27], 'sign': -1},
        {'class': 'S225', 'elements': [28], 'sign': -1},
        {'class': 'bS225', 'elements': [29], 'sign': -1},
        {'class': 'S227', 'elements': [30], 'sign': -1},
        {'class': 'bS227', 'elements': [31], 'sign': -1},
        {'class': 'S229', 'elements': [32], 'sign': -1},
        {'class': 'bS229', 'elements': [33], 'sign': -1},
        {'class': 'S2213', 'elements': [34], 'sign': -1},
        {'class': 'bS2213', 'elements': [35], 'sign': -1},
        {'class': 'S2215', 'elements': [36], 'sign': -1},
        {'class': 'bS2215', 'elements': [37], 'sign': -1},
        {'class': 'S2217', 'elements': [38], 'sign': -1},
        {'class': 'bS2217', 'elements': [39], 'sign': -1},
        {'class': 'S2219', 'elements': [40], 'sign': -1},
        {'class': 'bS2219', 'elements': [41], 'sign': -1},
        {'class': 'S2221', 'elements': [42], 'sign': -1},
        {'class': 'bS2221', 'elements': [43], 'sign': -1}
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2S22#/spin_orbitals',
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
                                    {'components': [{'e': Rational(1,1), 'function': 's', 'twoMs': 1}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'function': 's', 'twoMs': -1}], 'mu': 2}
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
                                    {'components': [{'e': Rational(1,1), 'function': 'p_z', 'twoMs': 1}], 'mu': 1},
                                    {'components': [{'e': Rational(-1,1), 'function': 'p_z', 'twoMs': -1}], 'mu': 2}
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
                                            {'e': Rational(1,1), 'function': 'p_x', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E3h',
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
                                            {'e': Rational(-1,1), 'function': 'p_x', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_y', 'twoMs': -1}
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
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'd_z2', 'twoMs': 1}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'function': 'd_z2', 'twoMs': -1}], 'mu': 2}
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
                                            {'e': Rational(1,1), 'function': 'd_yz', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E3h',
                                'dim': 2,
                                'from': {'irrep': '1E3hg', 'kappa': 1},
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
                                            {'e': Rational(1,1), 'function': 'd_yz', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_zx', 'twoMs': -1}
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
                                'corepresentation': '1E3h',
                                'dim': 2,
                                'from': {'irrep': '1E3hg', 'kappa': 1},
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
                                            {'e': Rational(-1,1), 'function': 'd_x2-y2', 'twoMs': 1},
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E5h',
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
                                            {'e': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': -1},
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': -1}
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
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'f_z3', 'twoMs': 1}], 'mu': 1},
                                    {'components': [{'e': Rational(-1,1), 'function': 'f_z3', 'twoMs': -1}], 'mu': 2}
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
                                            {'e': Rational(1,1), 'function': 'f_xz2', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E3h',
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
                                            {'e': Rational(-1,1), 'function': 'f_xz2', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': -1}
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
                                'corepresentation': '1E3h',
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
                                            {'e': Rational(1,1), 'function': 'f_z(x2-y2)', 'twoMs': 1},
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E5h',
                                'dim': 2,
                                'from': {'irrep': '1E5hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_z(x2-y2)', 'twoMs': 1},
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'function': 'f_z(x2-y2)', 'twoMs': -1},
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': '1E2u',
                        'partner': '2E2u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E5h',
                                'dim': 2,
                                'from': {'irrep': '1E5hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_x(x2-3y2)', 'twoMs': -1},
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_x(x2-3y2)', 'twoMs': 1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E7h',
                                'dim': 2,
                                'from': {'irrep': '1E7hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_x(x2-3y2)', 'twoMs': 1},
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'function': 'f_x(x2-3y2)', 'twoMs': -1},
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': '1E3u',
                        'partner': '2E3u'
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
                    'corepresentation': 'A11h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'A11hg',
            'terms': [{'corepresentation': 'A11h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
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
                    'corepresentation': '1E3h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E3hg',
            'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E5h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E5hg',
            'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E7h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E7hg',
            'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E9h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E9hg',
            'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A11h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'A11hu',
            'terms': [{'corepresentation': 'A11h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E1hu',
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
                        {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E3hu',
            'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E5h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E5hu',
            'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E7h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E7hu',
            'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E9h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E9hu',
            'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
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
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -7}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E9h',
                    'dim': 2,
                    'from': {'irrep': '1E9hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A11h',
                    'dim': 2,
                    'from': {'irrep': 'A11hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -11}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E9h',
                    'dim': 2,
                    'from': {'irrep': '1E9hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -9}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A11h',
                    'dim': 2,
                    'from': {'irrep': 'A11hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -7}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E9h',
                    'dim': 2,
                    'from': {'irrep': '1E9hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E9h',
                    'dim': 2,
                    'from': {'irrep': '1E9hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 13}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A11h',
                    'dim': 2,
                    'from': {'irrep': 'A11hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -11}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 15}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E9h',
                    'dim': 2,
                    'from': {'irrep': '1E9hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -9}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E9h',
                    'dim': 2,
                    'from': {'irrep': '1E9hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A11h',
                    'dim': 2,
                    'from': {'irrep': 'A11hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -17}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 17}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -7}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 15}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E9h',
                    'dim': 2,
                    'from': {'irrep': '1E9hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E9h',
                    'dim': 2,
                    'from': {'irrep': '1E9hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 13}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A11h',
                    'dim': 2,
                    'from': {'irrep': 'A11hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -11}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -19}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 19}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -17}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 15}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E9h',
                    'dim': 2,
                    'from': {'irrep': '1E9hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -9}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E9h',
                    'dim': 2,
                    'from': {'irrep': '1E9hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'A11h',
                    'dim': 2,
                    'from': {'irrep': 'A11hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -21}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 21}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -3}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -19}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 19}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -17}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 17}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': -7}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 15}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E9h',
                    'dim': 2,
                    'from': {'irrep': '1E9hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1E9h',
                    'dim': 2,
                    'from': {'irrep': '1E9hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'twoM': 13}], 'mu': 2}
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2S22#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            {'1E1h': 1, '1E3h': 0, '1E5h': 0, '1E7h': 0, '1E9h': 0, 'A11h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 0, '1E7h': 0, '1E9h': 0, 'A11h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 0, '1E9h': 0, 'A11h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1, '1E9h': 0, 'A11h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1, '1E9h': 1, 'A11h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1, '1E9h': 1, 'A11h': 1},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1, '1E9h': 2, 'A11h': 1}
        ],
        'twoJ_max': 13,
        'u': [
            {'1E1h': 1, '1E3h': 0, '1E5h': 0, '1E7h': 0, '1E9h': 0, 'A11h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 0, '1E7h': 0, '1E9h': 0, 'A11h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 0, '1E9h': 0, 'A11h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1, '1E9h': 0, 'A11h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1, '1E9h': 1, 'A11h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1, '1E9h': 1, 'A11h': 1},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1, '1E9h': 2, 'A11h': 1}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/S22-C11#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n05',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n05',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n02',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n05',
                'order': 4,
                'record': 'magnetic-double/2S2-C1#',
                'symbol': '2S_2(C_1)'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n05',
                'order': 11,
                'record': 'double/C11#',
                'symbol': 'C_11'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n01', 'n03'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n05',
                'order': 22,
                'record': 'double/2C11#',
                'symbol': '2C_11'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n02', 'n04'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n05',
                'order': 44,
                'record': 'magnetic-double/2S22-C11#',
                'symbol': '2S_22(C_11)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': 'A11h',
            'symmetrized_cube': [{'corepresentation': 'A11h', 'multiplicity': 2}],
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
                {'corepresentation': '1E3h', 'multiplicity': 1},
                {'corepresentation': '1E9h', 'multiplicity': 1}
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
                {'corepresentation': '1E5h', 'multiplicity': 1},
                {'corepresentation': '1E7h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E5', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1E7h',
            'symmetrized_cube': [
                {'corepresentation': '1E1h', 'multiplicity': 1},
                {'corepresentation': '1E7h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E4', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1E9h',
            'symmetrized_cube': [
                {'corepresentation': '1E5h', 'multiplicity': 1},
                {'corepresentation': '1E9h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E2', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2C11#/character_table/irreps',
    'vector_corepresentations': 'magnetic/S22-C11#/corepresentations',
    'vector_products': 'magnetic/S22-C11#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 9, '1,2': 4, '1,3': 18, '2,1': 12, '2,2': 8, '3,1': 18},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 9, '1,2': 12, '1,3': 18, '2,1': 4, '2,2': 8, '3,1': 18},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A11h',
            'series': {
                'axial_even': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3]
                },
                'polar_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3]
                },
                'polar_odd': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 4, '1,3': 16, '2,1': 12, '2,2': 8, '3,1': 16},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 12, '1,3': 16, '2,1': 4, '2,2': 8, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1h',
            'series': {
                'axial_even': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                },
                'polar_odd': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 6, '1,3': 6, '2,1': 6, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 6, '1,3': 6, '2,1': 6, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 10, '2,1': 6, '2,2': 8, '3,1': 10},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 6, '1,3': 10, '2,1': 4, '2,2': 8, '3,1': 10},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E3h',
            'series': {
                'axial_even': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 2, 0, 0, 0, 0, 0, 2, 0, 2, 2, 0, 0, 2, 0, 0, 0, 2, 0, 0, 1, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 2, 0, 0, 0, 0, 0, 2, 0, 2, 2, 0, 0, 2, 0, 0, 0, 2, 0, 0, 1, 1]
                },
                'polar_odd': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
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
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E5h',
            'series': {
                'axial_even': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 2, 0, 2, 0, 0, 0, 2, 2, 0, 0, 0, 0, 4, 0, 0, 0, 0, 1, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 2, 0, 2, 0, 0, 0, 2, 2, 0, 0, 0, 0, 4, 0, 0, 0, 0, 1, 1]
                },
                'polar_odd': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 8, '3,1': 8},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 8, '3,1': 8},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E7h',
            'series': {
                'axial_even': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 2, 0, 2, 0, 0, 0, 2, 2, 0, 0, 2, 0, 0, 0, 2, 0, 0, 1, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 2, 0, 2, 0, 0, 0, 2, 2, 0, 0, 2, 0, 0, 0, 2, 0, 0, 1, 1]
                },
                'polar_odd': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 8, '1,3': 6, '2,1': 8, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 8, '1,3': 6, '2,1': 8, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 4, '1,3': 14, '2,1': 8, '2,2': 8, '3,1': 14},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 8, '1,3': 14, '2,1': 4, '2,2': 8, '3,1': 14},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E9h',
            'series': {
                'axial_even': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 2, 0, 0, 0, 0, 0, 2, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 2, 0, 0, 0, 0, 0, 2, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                },
                'polar_odd': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 4, '1,3': 16, '2,1': 12, '2,2': 8, '3,1': 16},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 12, '1,3': 16, '2,1': 4, '2,2': 8, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                },
                'polar_odd': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 12, '1,2': 30, '1,3': 30, '2,1': 30, '2,2': 38, '3,1': 30},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 30, '1,3': 30, '2,1': 30, '2,2': 38, '3,1': 30},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 16, '1,2': 20, '1,3': 44, '2,1': 30, '2,2': 38, '3,1': 44},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 16, '1,2': 30, '1,3': 44, '2,1': 20, '2,2': 38, '3,1': 44},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 11], 'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 2]},
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [2, 6, 4, 4, 0, 0, 0, 0, 0, 4, 4, 8, 6, 6, 2, 2, 0, 0, 0, 2, 2, 6, 4, 2]
                },
                'polar_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [2, 6, 4, 4, 0, 0, 0, 0, 0, 4, 4, 8, 6, 6, 2, 2, 0, 0, 0, 2, 2, 6, 4, 2]
                },
                'polar_odd': {'denominator': [1, 2, 11], 'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 2]}
            }
        }
    ]
}
