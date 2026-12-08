# 2C11h-1p (2C_11h1'): data/json/2C11h-1p.json as a Python dict of SymPy values.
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
            'class': 'C11',
            'element_order': 44,
            'inverse_class': 'bC1110',
            'power_map': 'bC112'
        },
        {
            'ambivalent': False,
            'class': 'bC11',
            'element_order': 44,
            'inverse_class': 'C1110',
            'power_map': 'bC112'
        },
        {
            'ambivalent': False,
            'class': 'C112',
            'element_order': 44,
            'inverse_class': 'bC119',
            'power_map': 'bC114'
        },
        {
            'ambivalent': False,
            'class': 'bC112',
            'element_order': 44,
            'inverse_class': 'C119',
            'power_map': 'bC114'
        },
        {
            'ambivalent': False,
            'class': 'C113',
            'element_order': 44,
            'inverse_class': 'bC118',
            'power_map': 'C116'
        },
        {
            'ambivalent': False,
            'class': 'bC113',
            'element_order': 44,
            'inverse_class': 'C118',
            'power_map': 'C116'
        },
        {
            'ambivalent': False,
            'class': 'C114',
            'element_order': 44,
            'inverse_class': 'bC117',
            'power_map': 'C118'
        },
        {
            'ambivalent': False,
            'class': 'bC114',
            'element_order': 44,
            'inverse_class': 'C117',
            'power_map': 'C118'
        },
        {
            'ambivalent': False,
            'class': 'C115',
            'element_order': 44,
            'inverse_class': 'bC116',
            'power_map': 'C1110'
        },
        {
            'ambivalent': False,
            'class': 'bC115',
            'element_order': 44,
            'inverse_class': 'C116',
            'power_map': 'C1110'
        },
        {
            'ambivalent': False,
            'class': 'C116',
            'element_order': 44,
            'inverse_class': 'bC115',
            'power_map': 'C11'
        },
        {
            'ambivalent': False,
            'class': 'bC116',
            'element_order': 44,
            'inverse_class': 'C115',
            'power_map': 'C11'
        },
        {
            'ambivalent': False,
            'class': 'C117',
            'element_order': 44,
            'inverse_class': 'bC114',
            'power_map': 'C113'
        },
        {
            'ambivalent': False,
            'class': 'bC117',
            'element_order': 44,
            'inverse_class': 'C114',
            'power_map': 'C113'
        },
        {
            'ambivalent': False,
            'class': 'C118',
            'element_order': 44,
            'inverse_class': 'bC113',
            'power_map': 'C115'
        },
        {
            'ambivalent': False,
            'class': 'bC118',
            'element_order': 44,
            'inverse_class': 'C113',
            'power_map': 'C115'
        },
        {
            'ambivalent': False,
            'class': 'C119',
            'element_order': 44,
            'inverse_class': 'bC112',
            'power_map': 'bC117'
        },
        {
            'ambivalent': False,
            'class': 'bC119',
            'element_order': 44,
            'inverse_class': 'C112',
            'power_map': 'bC117'
        },
        {
            'ambivalent': False,
            'class': 'C1110',
            'element_order': 44,
            'inverse_class': 'bC11',
            'power_map': 'bC119'
        },
        {
            'ambivalent': False,
            'class': 'bC1110',
            'element_order': 44,
            'inverse_class': 'C11',
            'power_map': 'bC119'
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
            'class': 'S11',
            'element_order': 22,
            'inverse_class': 'bS1121',
            'power_map': 'C112'
        },
        {
            'ambivalent': False,
            'class': 'bS11',
            'element_order': 22,
            'inverse_class': 'S1121',
            'power_map': 'C112'
        },
        {
            'ambivalent': False,
            'class': 'S1113',
            'element_order': 22,
            'inverse_class': 'bS119',
            'power_map': 'C114'
        },
        {
            'ambivalent': False,
            'class': 'bS1113',
            'element_order': 22,
            'inverse_class': 'S119',
            'power_map': 'C114'
        },
        {
            'ambivalent': False,
            'class': 'S113',
            'element_order': 22,
            'inverse_class': 'bS1119',
            'power_map': 'bC116'
        },
        {
            'ambivalent': False,
            'class': 'bS113',
            'element_order': 22,
            'inverse_class': 'S1119',
            'power_map': 'bC116'
        },
        {
            'ambivalent': False,
            'class': 'S1115',
            'element_order': 22,
            'inverse_class': 'bS117',
            'power_map': 'bC118'
        },
        {
            'ambivalent': False,
            'class': 'bS1115',
            'element_order': 22,
            'inverse_class': 'S117',
            'power_map': 'bC118'
        },
        {
            'ambivalent': False,
            'class': 'S115',
            'element_order': 22,
            'inverse_class': 'bS1117',
            'power_map': 'bC1110'
        },
        {
            'ambivalent': False,
            'class': 'bS115',
            'element_order': 22,
            'inverse_class': 'S1117',
            'power_map': 'bC1110'
        },
        {
            'ambivalent': False,
            'class': 'S1117',
            'element_order': 22,
            'inverse_class': 'bS115',
            'power_map': 'bC11'
        },
        {
            'ambivalent': False,
            'class': 'bS1117',
            'element_order': 22,
            'inverse_class': 'S115',
            'power_map': 'bC11'
        },
        {
            'ambivalent': False,
            'class': 'S117',
            'element_order': 22,
            'inverse_class': 'bS1115',
            'power_map': 'bC113'
        },
        {
            'ambivalent': False,
            'class': 'bS117',
            'element_order': 22,
            'inverse_class': 'S1115',
            'power_map': 'bC113'
        },
        {
            'ambivalent': False,
            'class': 'S1119',
            'element_order': 22,
            'inverse_class': 'bS113',
            'power_map': 'bC115'
        },
        {
            'ambivalent': False,
            'class': 'bS1119',
            'element_order': 22,
            'inverse_class': 'S113',
            'power_map': 'bC115'
        },
        {
            'ambivalent': False,
            'class': 'S119',
            'element_order': 22,
            'inverse_class': 'bS1113',
            'power_map': 'C117'
        },
        {
            'ambivalent': False,
            'class': 'bS119',
            'element_order': 22,
            'inverse_class': 'S1113',
            'power_map': 'C117'
        },
        {
            'ambivalent': False,
            'class': 'S1121',
            'element_order': 22,
            'inverse_class': 'bS11',
            'power_map': 'C119'
        },
        {
            'ambivalent': False,
            'class': 'bS1121',
            'element_order': 22,
            'inverse_class': 'S11',
            'power_map': 'C119'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': [
            'Ap',
            '1E1p',
            '1E2p',
            '1E3p',
            '1E4p',
            '1E5p',
            'App',
            '1E1pp',
            '1E2pp',
            '1E3pp',
            '1E4pp',
            '1E5pp',
            'E1hp',
            'E3hp',
            'E5hp',
            'E7hp',
            'E9hp',
            'E11hp',
            'E13hp',
            'E15hp',
            'E17hp',
            'E19hp',
            'E21hp'
        ],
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/1/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E21hp',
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
                'a': '1E1p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E19hp',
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
                'a': '1E1p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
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
                'a': '1E1p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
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
                'a': '1E1p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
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
                'a': '1E1p',
                'b': 'E19hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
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
                'a': '1E2p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/66/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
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
                'a': '1E2p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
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
                'a': '1E2p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/70/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/71/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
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
                'a': '1E2p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/72/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/73/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E19hp',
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
                'a': '1E2p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/74/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/75/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E21hp',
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
                'a': '1E2p',
                'b': 'E21hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/76/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/110/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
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
                'a': '1E3p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/111/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/112/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E21hp',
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
                'a': '1E3p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/113/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/114/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E19hp',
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
                'a': '1E3p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/115/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/116/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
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
                'a': '1E3p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/117/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/118/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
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
                'a': '1E3p',
                'b': 'E19hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/119/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/120/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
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
                'a': '1E4p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/154/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/155/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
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
                'a': '1E4p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/156/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/157/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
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
                'a': '1E4p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/158/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/159/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E19hp',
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
                'a': '1E4p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/160/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/161/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E21hp',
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
                'a': '1E4p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/162/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/163/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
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
                'a': '1E4p',
                'b': 'E21hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/164/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/198/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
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
                'a': '1E5p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/199/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/200/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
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
                'a': '1E5p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/201/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/202/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E21hp',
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
                'a': '1E5p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/203/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/204/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E19hp',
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
                'a': '1E5p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/205/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/206/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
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
                'a': '1E5p',
                'b': 'E19hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/207/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/208/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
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
                'a': 'App',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E21hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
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
                        'c': 'E19hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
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
                        'c': 'E17hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E19hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E21hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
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
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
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
                'a': '1E1pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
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
                'a': '1E1pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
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
                'a': '1E1pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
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
                'a': '1E1pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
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
                'a': '1E1pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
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
                'a': '1E1pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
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
                'a': '1E1pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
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
                'a': '1E1pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E19hp',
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
                'a': '1E1pp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E21hp',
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
                'a': '1E1pp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E19hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E21hp',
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
                'a': '1E2pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E19hp',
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
                'a': '1E2pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E21hp',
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
                'a': '1E2pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E21hp',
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
                'a': '1E2pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E19hp',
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
                'a': '1E2pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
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
                'a': '1E2pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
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
                'a': '1E2pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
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
                'a': '1E2pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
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
                'a': '1E2pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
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
                'a': '1E2pp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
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
                'a': '1E2pp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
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
                'a': '1E3pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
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
                'a': '1E3pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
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
                'a': '1E3pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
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
                'a': '1E3pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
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
                'a': '1E3pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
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
                'a': '1E3pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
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
                'a': '1E3pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E19hp',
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
                'a': '1E3pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E21hp',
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
                'a': '1E3pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E21hp',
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
                'a': '1E3pp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E19hp',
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
                'a': '1E3pp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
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
                'a': '1E4pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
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
                'a': '1E4pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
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
                'a': '1E4pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E19hp',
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
                'a': '1E4pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E21hp',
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
                'a': '1E4pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E21hp',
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
                'a': '1E4pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E19hp',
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
                'a': '1E4pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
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
                'a': '1E4pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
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
                'a': '1E4pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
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
                'a': '1E4pp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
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
                'a': '1E4pp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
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
                'a': '1E5pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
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
                'a': '1E5pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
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
                'a': '1E5pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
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
                'a': '1E5pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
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
                'a': '1E5pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E19hp',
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
                'a': '1E5pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E21hp',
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
                'a': '1E5pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E21hp',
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
                'a': '1E5pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E19hp',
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
                'a': '1E5pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E7hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E17hp',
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
                'a': '1E5pp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E9hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E15hp',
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
                'a': '1E5pp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E11hp',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E13hp',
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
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
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/484/couplings/0',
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
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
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
                'a': 'E1hp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/486/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3pp',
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
                'a': 'E1hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/488/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E5pp',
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
                'a': 'E1hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E4pp',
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
                'a': 'E1hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/491/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E2pp',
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
                'a': 'E1hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/493/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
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
                        'c': 'Ap',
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
                        'c': '1E3pp',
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
                'a': 'E3hp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/507/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E5pp',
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
                'a': 'E3hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/509/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/510/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/511/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/512/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E4pp',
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
                'a': 'E3hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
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
                'b': 'E21hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E2pp',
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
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
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'c': '1E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/527/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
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
                'a': 'E5hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E4pp',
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
                'a': 'E5hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3pp',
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
                'a': 'E5hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E2pp',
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
                'a': 'E5hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E5pp',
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
                'a': 'E5hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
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
                'a': 'E5hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/534/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/535/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ap',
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
                        'c': 'Ap',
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
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/547/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/548/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/549/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/550/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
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
                'a': 'E7hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/552/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E2pp',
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
                'a': 'E7hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E4pp',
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
                'a': 'E9hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ap',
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
                        'c': 'Ap',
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
                        'c': '1E2pp',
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
                'a': 'E9hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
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
                'a': 'E9hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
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
                'a': 'E9hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3pp',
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
                'a': 'E9hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/570/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E5pp',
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
                'a': 'E9hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/572/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ap',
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
                        'c': 'Ap',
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
                'a': 'E11hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/585/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E2pp',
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
                'a': 'E11hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/587/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E4pp',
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
                'a': 'E11hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/589/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ap',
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
                        'c': 'Ap',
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
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/601/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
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
                'a': 'E13hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/603/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3pp',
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
                'a': 'E13hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E5pp',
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
                'a': 'E15hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ap',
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
                        'c': 'Ap',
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
                        'c': '1E4pp',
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
                'a': 'E15hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/618/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/619/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/620/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ap',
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
                        'c': 'Ap',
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
                        'c': '1E5pp',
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
                'a': 'E17hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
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
                'a': 'E17hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3pp',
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
                'a': 'E19hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ap',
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
                        'c': 'Ap',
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
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/646/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/647/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E21hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ap',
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
                        'c': 'Ap',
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
                        'c': '1E1pp',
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
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                Rational(0,1),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)))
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
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)))
            ],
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
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1)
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
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)))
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
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                Rational(0,1),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44)))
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
            ['bC115', 'bC116'],
            ['sh', 'bsh'],
            ['S11', 'S1121'],
            ['bS11', 'bS1121'],
            ['S1113', 'S119'],
            ['bS1113', 'bS119'],
            ['S113', 'S1119'],
            ['bS113', 'bS1119'],
            ['S1115', 'S117'],
            ['bS1115', 'bS117'],
            ['S115', 'S1117'],
            ['bS115', 'bS1117']
        ],
        'rows': [
            ['E1hp', 'E1hpp'],
            ['E3hp', 'E3hpp'],
            ['E5hp', 'E5hpp'],
            ['E7hp', 'E7hpp'],
            ['E9hp', 'E9hpp'],
            ['E11hp', 'E11hpp'],
            ['E13hp', 'E13hpp'],
            ['E15hp', 'E15hpp'],
            ['E17hp', 'E17hpp'],
            ['E19hp', 'E19hpp'],
            ['E21hp', 'E21hpp']
        ]
    },
    'corepresentations': [
        {'case': 'c', 'irrep': 'E1hp', 'partner': 'E1hpp'},
        {'case': 'c', 'irrep': 'E3hp', 'partner': 'E3hpp'},
        {'case': 'c', 'irrep': 'E5hp', 'partner': 'E5hpp'},
        {'case': 'c', 'irrep': 'E7hp', 'partner': 'E7hpp'},
        {'case': 'c', 'irrep': 'E9hp', 'partner': 'E9hpp'},
        {'case': 'c', 'irrep': 'E11hp', 'partner': 'E11hpp'},
        {'case': 'c', 'irrep': 'E13hp', 'partner': 'E13hpp'},
        {'case': 'c', 'irrep': 'E15hp', 'partner': 'E15hpp'},
        {'case': 'c', 'irrep': 'E17hp', 'partner': 'E17hpp'},
        {'case': 'c', 'irrep': 'E19hp', 'partner': 'E19hpp'},
        {'case': 'c', 'irrep': 'E21hp', 'partner': 'E21hpp'}
    ],
    'fusion': {
        'corepresentations': [
            'Ap',
            '1E1p',
            '1E2p',
            '1E3p',
            '1E4p',
            '1E5p',
            'App',
            '1E1pp',
            '1E2pp',
            '1E3pp',
            '1E4pp',
            '1E5pp',
            'E1hp',
            'E3hp',
            'E5hp',
            'E7hp',
            'E9hp',
            'E11hp',
            'E13hp',
            'E15hp',
            'E17hp',
            'E19hp',
            'E21hp'
        ],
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
                'a': 'Ap',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E1hp',
                'terms': [
                    {'corepresentation': 'E19hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1p',
                'b': 'E3hp',
                'terms': [
                    {'corepresentation': 'E17hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1p',
                'b': 'E5hp',
                'terms': [
                    {'corepresentation': 'E15hp', 'multiplicity': 1},
                    {'corepresentation': 'E19hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1p',
                'b': 'E7hp',
                'terms': [
                    {'corepresentation': 'E13hp', 'multiplicity': 1},
                    {'corepresentation': 'E17hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1p',
                'b': 'E9hp',
                'terms': [
                    {'corepresentation': 'E11hp', 'multiplicity': 1},
                    {'corepresentation': 'E15hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1p',
                'b': 'E11hp',
                'terms': [
                    {'corepresentation': 'E9hp', 'multiplicity': 1},
                    {'corepresentation': 'E13hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1p',
                'b': 'E13hp',
                'terms': [
                    {'corepresentation': 'E7hp', 'multiplicity': 1},
                    {'corepresentation': 'E11hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1p',
                'b': 'E15hp',
                'terms': [
                    {'corepresentation': 'E5hp', 'multiplicity': 1},
                    {'corepresentation': 'E9hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1p',
                'b': 'E17hp',
                'terms': [
                    {'corepresentation': 'E3hp', 'multiplicity': 1},
                    {'corepresentation': 'E7hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1p',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E5hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1p',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E3hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2p',
                'b': 'E1hp',
                'terms': [
                    {'corepresentation': 'E3hp', 'multiplicity': 1},
                    {'corepresentation': 'E5hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2p',
                'b': 'E3hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E7hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2p',
                'b': 'E5hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E9hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2p',
                'b': 'E7hp',
                'terms': [
                    {'corepresentation': 'E3hp', 'multiplicity': 1},
                    {'corepresentation': 'E11hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2p',
                'b': 'E9hp',
                'terms': [
                    {'corepresentation': 'E5hp', 'multiplicity': 1},
                    {'corepresentation': 'E13hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2p',
                'b': 'E11hp',
                'terms': [
                    {'corepresentation': 'E7hp', 'multiplicity': 1},
                    {'corepresentation': 'E15hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2p',
                'b': 'E13hp',
                'terms': [
                    {'corepresentation': 'E9hp', 'multiplicity': 1},
                    {'corepresentation': 'E17hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2p',
                'b': 'E15hp',
                'terms': [
                    {'corepresentation': 'E11hp', 'multiplicity': 1},
                    {'corepresentation': 'E19hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2p',
                'b': 'E17hp',
                'terms': [
                    {'corepresentation': 'E13hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2p',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': 'E15hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2p',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': 'E17hp', 'multiplicity': 1},
                    {'corepresentation': 'E19hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3p',
                'b': 'E1hp',
                'terms': [
                    {'corepresentation': 'E15hp', 'multiplicity': 1},
                    {'corepresentation': 'E17hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3p',
                'b': 'E3hp',
                'terms': [
                    {'corepresentation': 'E13hp', 'multiplicity': 1},
                    {'corepresentation': 'E19hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3p',
                'b': 'E5hp',
                'terms': [
                    {'corepresentation': 'E11hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3p',
                'b': 'E7hp',
                'terms': [
                    {'corepresentation': 'E9hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3p',
                'b': 'E9hp',
                'terms': [
                    {'corepresentation': 'E7hp', 'multiplicity': 1},
                    {'corepresentation': 'E19hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3p',
                'b': 'E11hp',
                'terms': [
                    {'corepresentation': 'E5hp', 'multiplicity': 1},
                    {'corepresentation': 'E17hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3p',
                'b': 'E13hp',
                'terms': [
                    {'corepresentation': 'E3hp', 'multiplicity': 1},
                    {'corepresentation': 'E15hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3p',
                'b': 'E15hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E13hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3p',
                'b': 'E17hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E11hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3p',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': 'E3hp', 'multiplicity': 1},
                    {'corepresentation': 'E9hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3p',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': 'E5hp', 'multiplicity': 1},
                    {'corepresentation': 'E7hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4p',
                'b': 'E1hp',
                'terms': [
                    {'corepresentation': 'E7hp', 'multiplicity': 1},
                    {'corepresentation': 'E9hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4p',
                'b': 'E3hp',
                'terms': [
                    {'corepresentation': 'E5hp', 'multiplicity': 1},
                    {'corepresentation': 'E11hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4p',
                'b': 'E5hp',
                'terms': [
                    {'corepresentation': 'E3hp', 'multiplicity': 1},
                    {'corepresentation': 'E13hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4p',
                'b': 'E7hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E15hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4p',
                'b': 'E9hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E17hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4p',
                'b': 'E11hp',
                'terms': [
                    {'corepresentation': 'E3hp', 'multiplicity': 1},
                    {'corepresentation': 'E19hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4p',
                'b': 'E13hp',
                'terms': [
                    {'corepresentation': 'E5hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4p',
                'b': 'E15hp',
                'terms': [
                    {'corepresentation': 'E7hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4p',
                'b': 'E17hp',
                'terms': [
                    {'corepresentation': 'E9hp', 'multiplicity': 1},
                    {'corepresentation': 'E19hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4p',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': 'E11hp', 'multiplicity': 1},
                    {'corepresentation': 'E17hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4p',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': 'E13hp', 'multiplicity': 1},
                    {'corepresentation': 'E15hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5p',
                'b': 'E1hp',
                'terms': [
                    {'corepresentation': 'E11hp', 'multiplicity': 1},
                    {'corepresentation': 'E13hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5p',
                'b': 'E3hp',
                'terms': [
                    {'corepresentation': 'E9hp', 'multiplicity': 1},
                    {'corepresentation': 'E15hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5p',
                'b': 'E5hp',
                'terms': [
                    {'corepresentation': 'E7hp', 'multiplicity': 1},
                    {'corepresentation': 'E17hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5p',
                'b': 'E7hp',
                'terms': [
                    {'corepresentation': 'E5hp', 'multiplicity': 1},
                    {'corepresentation': 'E19hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5p',
                'b': 'E9hp',
                'terms': [
                    {'corepresentation': 'E3hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5p',
                'b': 'E11hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5p',
                'b': 'E13hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E19hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5p',
                'b': 'E15hp',
                'terms': [
                    {'corepresentation': 'E3hp', 'multiplicity': 1},
                    {'corepresentation': 'E17hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5p',
                'b': 'E17hp',
                'terms': [
                    {'corepresentation': 'E5hp', 'multiplicity': 1},
                    {'corepresentation': 'E15hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5p',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': 'E7hp', 'multiplicity': 1},
                    {'corepresentation': 'E13hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5p',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': 'E9hp', 'multiplicity': 1},
                    {'corepresentation': 'E11hp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'App',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E21hp',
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
                    {'corepresentation': 'E7hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E7hp',
                'terms': [
                    {'corepresentation': 'E5hp', 'multiplicity': 1},
                    {'corepresentation': 'E9hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E9hp',
                'terms': [
                    {'corepresentation': 'E7hp', 'multiplicity': 1},
                    {'corepresentation': 'E11hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E11hp',
                'terms': [
                    {'corepresentation': 'E9hp', 'multiplicity': 1},
                    {'corepresentation': 'E13hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E13hp',
                'terms': [
                    {'corepresentation': 'E11hp', 'multiplicity': 1},
                    {'corepresentation': 'E15hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E15hp',
                'terms': [
                    {'corepresentation': 'E13hp', 'multiplicity': 1},
                    {'corepresentation': 'E17hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E17hp',
                'terms': [
                    {'corepresentation': 'E15hp', 'multiplicity': 1},
                    {'corepresentation': 'E19hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': 'E17hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': 'E19hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E1hp',
                'terms': [
                    {'corepresentation': 'E17hp', 'multiplicity': 1},
                    {'corepresentation': 'E19hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E3hp',
                'terms': [
                    {'corepresentation': 'E15hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E5hp',
                'terms': [
                    {'corepresentation': 'E13hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E7hp',
                'terms': [
                    {'corepresentation': 'E11hp', 'multiplicity': 1},
                    {'corepresentation': 'E19hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E9hp',
                'terms': [
                    {'corepresentation': 'E9hp', 'multiplicity': 1},
                    {'corepresentation': 'E17hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E11hp',
                'terms': [
                    {'corepresentation': 'E7hp', 'multiplicity': 1},
                    {'corepresentation': 'E15hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E13hp',
                'terms': [
                    {'corepresentation': 'E5hp', 'multiplicity': 1},
                    {'corepresentation': 'E13hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E15hp',
                'terms': [
                    {'corepresentation': 'E3hp', 'multiplicity': 1},
                    {'corepresentation': 'E11hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E17hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E9hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E7hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': 'E3hp', 'multiplicity': 1},
                    {'corepresentation': 'E5hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E1hp',
                'terms': [
                    {'corepresentation': 'E5hp', 'multiplicity': 1},
                    {'corepresentation': 'E7hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E3hp',
                'terms': [
                    {'corepresentation': 'E3hp', 'multiplicity': 1},
                    {'corepresentation': 'E9hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E5hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E11hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E7hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E13hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E9hp',
                'terms': [
                    {'corepresentation': 'E3hp', 'multiplicity': 1},
                    {'corepresentation': 'E15hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E11hp',
                'terms': [
                    {'corepresentation': 'E5hp', 'multiplicity': 1},
                    {'corepresentation': 'E17hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E13hp',
                'terms': [
                    {'corepresentation': 'E7hp', 'multiplicity': 1},
                    {'corepresentation': 'E19hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E15hp',
                'terms': [
                    {'corepresentation': 'E9hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E17hp',
                'terms': [
                    {'corepresentation': 'E11hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': 'E13hp', 'multiplicity': 1},
                    {'corepresentation': 'E19hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': 'E15hp', 'multiplicity': 1},
                    {'corepresentation': 'E17hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E1hp',
                'terms': [
                    {'corepresentation': 'E13hp', 'multiplicity': 1},
                    {'corepresentation': 'E15hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E3hp',
                'terms': [
                    {'corepresentation': 'E11hp', 'multiplicity': 1},
                    {'corepresentation': 'E17hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E5hp',
                'terms': [
                    {'corepresentation': 'E9hp', 'multiplicity': 1},
                    {'corepresentation': 'E19hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E7hp',
                'terms': [
                    {'corepresentation': 'E7hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E9hp',
                'terms': [
                    {'corepresentation': 'E5hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E11hp',
                'terms': [
                    {'corepresentation': 'E3hp', 'multiplicity': 1},
                    {'corepresentation': 'E19hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E13hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E17hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E15hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E15hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E17hp',
                'terms': [
                    {'corepresentation': 'E3hp', 'multiplicity': 1},
                    {'corepresentation': 'E13hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': 'E5hp', 'multiplicity': 1},
                    {'corepresentation': 'E11hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': 'E7hp', 'multiplicity': 1},
                    {'corepresentation': 'E9hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E1hp',
                'terms': [
                    {'corepresentation': 'E9hp', 'multiplicity': 1},
                    {'corepresentation': 'E11hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E3hp',
                'terms': [
                    {'corepresentation': 'E7hp', 'multiplicity': 1},
                    {'corepresentation': 'E13hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E5hp',
                'terms': [
                    {'corepresentation': 'E5hp', 'multiplicity': 1},
                    {'corepresentation': 'E15hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E7hp',
                'terms': [
                    {'corepresentation': 'E3hp', 'multiplicity': 1},
                    {'corepresentation': 'E17hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E9hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E19hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E11hp',
                'terms': [
                    {'corepresentation': 'E1hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E13hp',
                'terms': [
                    {'corepresentation': 'E3hp', 'multiplicity': 1},
                    {'corepresentation': 'E21hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E15hp',
                'terms': [
                    {'corepresentation': 'E5hp', 'multiplicity': 1},
                    {'corepresentation': 'E19hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E17hp',
                'terms': [
                    {'corepresentation': 'E7hp', 'multiplicity': 1},
                    {'corepresentation': 'E17hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': 'E9hp', 'multiplicity': 1},
                    {'corepresentation': 'E15hp', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': 'E11hp', 'multiplicity': 1},
                    {'corepresentation': 'E13hp', 'multiplicity': 1}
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
                    {'corepresentation': '1E2p', 'multiplicity': 1},
                    {'corepresentation': '1E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E5hp',
                'terms': [
                    {'corepresentation': '1E2p', 'multiplicity': 1},
                    {'corepresentation': '1E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E7hp',
                'terms': [
                    {'corepresentation': '1E4p', 'multiplicity': 1},
                    {'corepresentation': '1E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E9hp',
                'terms': [
                    {'corepresentation': '1E4p', 'multiplicity': 1},
                    {'corepresentation': '1E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E11hp',
                'terms': [
                    {'corepresentation': '1E5p', 'multiplicity': 1},
                    {'corepresentation': '1E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E13hp',
                'terms': [
                    {'corepresentation': '1E5p', 'multiplicity': 1},
                    {'corepresentation': '1E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E15hp',
                'terms': [
                    {'corepresentation': '1E3p', 'multiplicity': 1},
                    {'corepresentation': '1E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E17hp',
                'terms': [
                    {'corepresentation': '1E3p', 'multiplicity': 1},
                    {'corepresentation': '1E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': '1E1p', 'multiplicity': 1},
                    {'corepresentation': '1E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E21hp',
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
                    {'corepresentation': '1E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E5hp',
                'terms': [
                    {'corepresentation': '1E4p', 'multiplicity': 1},
                    {'corepresentation': '1E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E7hp',
                'terms': [
                    {'corepresentation': '1E2p', 'multiplicity': 1},
                    {'corepresentation': '1E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E9hp',
                'terms': [
                    {'corepresentation': '1E5p', 'multiplicity': 1},
                    {'corepresentation': '1E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E11hp',
                'terms': [
                    {'corepresentation': '1E4p', 'multiplicity': 1},
                    {'corepresentation': '1E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E13hp',
                'terms': [
                    {'corepresentation': '1E3p', 'multiplicity': 1},
                    {'corepresentation': '1E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E15hp',
                'terms': [
                    {'corepresentation': '1E5p', 'multiplicity': 1},
                    {'corepresentation': '1E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E17hp',
                'terms': [
                    {'corepresentation': '1E1p', 'multiplicity': 1},
                    {'corepresentation': '1E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': '1E3p', 'multiplicity': 1},
                    {'corepresentation': 'App', 'multiplicity': 2}
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': '1E1p', 'multiplicity': 1},
                    {'corepresentation': '1E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E5hp',
                'terms': [
                    {'corepresentation': 'Ap', 'multiplicity': 2},
                    {'corepresentation': '1E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E7hp',
                'terms': [
                    {'corepresentation': '1E5p', 'multiplicity': 1},
                    {'corepresentation': '1E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E9hp',
                'terms': [
                    {'corepresentation': '1E2p', 'multiplicity': 1},
                    {'corepresentation': '1E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E11hp',
                'terms': [
                    {'corepresentation': '1E3p', 'multiplicity': 1},
                    {'corepresentation': '1E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E13hp',
                'terms': [
                    {'corepresentation': '1E4p', 'multiplicity': 1},
                    {'corepresentation': '1E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E15hp',
                'terms': [
                    {'corepresentation': '1E1p', 'multiplicity': 1},
                    {'corepresentation': '1E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E17hp',
                'terms': [
                    {'corepresentation': '1E5p', 'multiplicity': 1},
                    {'corepresentation': 'App', 'multiplicity': 2}
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': '1E1p', 'multiplicity': 1},
                    {'corepresentation': '1E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': '1E3p', 'multiplicity': 1},
                    {'corepresentation': '1E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E7hp',
                'terms': [
                    {'corepresentation': 'Ap', 'multiplicity': 2},
                    {'corepresentation': '1E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E9hp',
                'terms': [
                    {'corepresentation': '1E3p', 'multiplicity': 1},
                    {'corepresentation': '1E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E11hp',
                'terms': [
                    {'corepresentation': '1E2p', 'multiplicity': 1},
                    {'corepresentation': '1E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E13hp',
                'terms': [
                    {'corepresentation': '1E1p', 'multiplicity': 1},
                    {'corepresentation': '1E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E15hp',
                'terms': [
                    {'corepresentation': '1E4p', 'multiplicity': 1},
                    {'corepresentation': 'App', 'multiplicity': 2}
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E17hp',
                'terms': [
                    {'corepresentation': '1E1p', 'multiplicity': 1},
                    {'corepresentation': '1E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': '1E5p', 'multiplicity': 1},
                    {'corepresentation': '1E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': '1E3p', 'multiplicity': 1},
                    {'corepresentation': '1E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E9hp',
                'terms': [
                    {'corepresentation': 'Ap', 'multiplicity': 2},
                    {'corepresentation': '1E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E11hp',
                'terms': [
                    {'corepresentation': '1E1p', 'multiplicity': 1},
                    {'corepresentation': '1E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E13hp',
                'terms': [
                    {'corepresentation': '1E2p', 'multiplicity': 1},
                    {'corepresentation': 'App', 'multiplicity': 2}
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E15hp',
                'terms': [
                    {'corepresentation': '1E1p', 'multiplicity': 1},
                    {'corepresentation': '1E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E17hp',
                'terms': [
                    {'corepresentation': '1E4p', 'multiplicity': 1},
                    {'corepresentation': '1E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': '1E3p', 'multiplicity': 1},
                    {'corepresentation': '1E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': '1E5p', 'multiplicity': 1},
                    {'corepresentation': '1E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E11hp',
                'terms': [
                    {'corepresentation': 'Ap', 'multiplicity': 2},
                    {'corepresentation': 'App', 'multiplicity': 2}
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E13hp',
                'terms': [
                    {'corepresentation': '1E1p', 'multiplicity': 1},
                    {'corepresentation': '1E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E15hp',
                'terms': [
                    {'corepresentation': '1E2p', 'multiplicity': 1},
                    {'corepresentation': '1E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E17hp',
                'terms': [
                    {'corepresentation': '1E3p', 'multiplicity': 1},
                    {'corepresentation': '1E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': '1E4p', 'multiplicity': 1},
                    {'corepresentation': '1E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': '1E5p', 'multiplicity': 1},
                    {'corepresentation': '1E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E13hp',
                'terms': [
                    {'corepresentation': 'Ap', 'multiplicity': 2},
                    {'corepresentation': '1E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E15hp',
                'terms': [
                    {'corepresentation': '1E3p', 'multiplicity': 1},
                    {'corepresentation': '1E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E17hp',
                'terms': [
                    {'corepresentation': '1E2p', 'multiplicity': 1},
                    {'corepresentation': '1E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': '1E5p', 'multiplicity': 1},
                    {'corepresentation': '1E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': '1E4p', 'multiplicity': 1},
                    {'corepresentation': '1E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E15hp',
                'terms': [
                    {'corepresentation': 'Ap', 'multiplicity': 2},
                    {'corepresentation': '1E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E17hp',
                'terms': [
                    {'corepresentation': '1E5p', 'multiplicity': 1},
                    {'corepresentation': '1E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': '1E2p', 'multiplicity': 1},
                    {'corepresentation': '1E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': '1E4p', 'multiplicity': 1},
                    {'corepresentation': '1E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E17hp',
                'terms': [
                    {'corepresentation': 'Ap', 'multiplicity': 2},
                    {'corepresentation': '1E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': '1E4p', 'multiplicity': 1},
                    {'corepresentation': '1E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': '1E2p', 'multiplicity': 1},
                    {'corepresentation': '1E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E19hp',
                'b': 'E19hp',
                'terms': [
                    {'corepresentation': 'Ap', 'multiplicity': 2},
                    {'corepresentation': '1E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E19hp',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': '1E2p', 'multiplicity': 1},
                    {'corepresentation': '1E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E21hp',
                'b': 'E21hp',
                'terms': [
                    {'corepresentation': 'Ap', 'multiplicity': 2},
                    {'corepresentation': '1E1pp', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2C11h#',
        'abstract_type': 'Z_44 x Z_2',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/C11h-1p#',
        'gap_smallgroup_id': [88, 8],
        'hermann_mauguin': "^d-221'",
        'magnetic_type': 'II',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2D_infh1'"},
        'symbol': "2C_11h1'",
        'symmetry_number': 'rotation/C11h#/group/symmetry_number'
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
                    'degree': 44
                },
                {
                    'components': [{'generator': 2, 'q': [1, 1]}, {'generator': 3, 'q': [-1, 1]}],
                    'degree': 44,
                    'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                }
            ],
            'real_form': 'non-split',
            'relation': {
                'degree': 88,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(-1,1)},
                    {'exponents': [0, 2, 0], 'value': Rational(-1,1)},
                    {'exponents': [44, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2C11h#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'c',
                    'irrep': '1E1p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/0',
                    'partner': '2E1p'
                },
                {
                    'case': 'c',
                    'irrep': '2E1p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/1',
                    'partner': '1E1p'
                },
                {
                    'case': 'c',
                    'irrep': '1E2p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/2',
                    'partner': '2E2p'
                },
                {
                    'case': 'c',
                    'irrep': '2E2p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/3',
                    'partner': '1E2p'
                },
                {
                    'case': 'c',
                    'irrep': '1E3p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/4',
                    'partner': '2E3p'
                },
                {
                    'case': 'c',
                    'irrep': '2E3p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/5',
                    'partner': '1E3p'
                },
                {
                    'case': 'c',
                    'irrep': '1E4p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/6',
                    'partner': '2E4p'
                },
                {
                    'case': 'c',
                    'irrep': '2E4p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/7',
                    'partner': '1E4p'
                },
                {
                    'case': 'c',
                    'irrep': '1E5p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/8',
                    'partner': '2E5p'
                },
                {
                    'case': 'c',
                    'irrep': '2E5p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/9',
                    'partner': '1E5p'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': Rational(1,1), 'generator': 1}, {'e': Rational(1,1), 'generator': 2}],
                            'degree': 22
                        },
                        {
                            'components': [{'generator': 1, 'q': [1, 1]}, {'generator': 2, 'q': [-1, 1]}],
                            'degree': 22,
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                        }
                    ],
                    'irrep': 'App',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/10'
                },
                {
                    'case': 'c',
                    'irrep': '1E1pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/11',
                    'partner': '2E1pp'
                },
                {
                    'case': 'c',
                    'irrep': '2E1pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/12',
                    'partner': '1E1pp'
                },
                {
                    'case': 'c',
                    'irrep': '1E2pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/13',
                    'partner': '2E2pp'
                },
                {
                    'case': 'c',
                    'irrep': '2E2pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/14',
                    'partner': '1E2pp'
                },
                {
                    'case': 'c',
                    'irrep': '1E3pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/15',
                    'partner': '2E3pp'
                },
                {
                    'case': 'c',
                    'irrep': '2E3pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/16',
                    'partner': '1E3pp'
                },
                {
                    'case': 'c',
                    'irrep': '1E4pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/17',
                    'partner': '2E4pp'
                },
                {
                    'case': 'c',
                    'irrep': '2E4pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/18',
                    'partner': '1E4pp'
                },
                {
                    'case': 'c',
                    'irrep': '1E5pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/19',
                    'partner': '2E5pp'
                },
                {
                    'case': 'c',
                    'irrep': '2E5pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/20',
                    'partner': '1E5pp'
                },
                {
                    'case': 'c',
                    'irrep': 'E1hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/21',
                    'partner': 'E1hpp'
                },
                {
                    'case': 'c',
                    'irrep': 'E3hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/22',
                    'partner': 'E3hpp'
                },
                {
                    'case': 'c',
                    'irrep': 'E5hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/23',
                    'partner': 'E5hpp'
                },
                {
                    'case': 'c',
                    'irrep': 'E7hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/24',
                    'partner': 'E7hpp'
                },
                {
                    'case': 'c',
                    'irrep': 'E9hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/25',
                    'partner': 'E9hpp'
                },
                {
                    'case': 'c',
                    'irrep': 'E11hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/26',
                    'partner': 'E11hpp'
                },
                {
                    'case': 'c',
                    'irrep': 'E13hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/27',
                    'partner': 'E13hpp'
                },
                {
                    'case': 'c',
                    'irrep': 'E15hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/28',
                    'partner': 'E15hpp'
                },
                {
                    'case': 'c',
                    'irrep': 'E17hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/29',
                    'partner': 'E17hpp'
                },
                {
                    'case': 'c',
                    'irrep': 'E19hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/30',
                    'partner': 'E19hpp'
                },
                {
                    'case': 'c',
                    'irrep': 'E21hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/31',
                    'partner': 'E21hpp'
                },
                {
                    'case': 'c',
                    'irrep': 'E1hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/32',
                    'partner': 'E1hp'
                },
                {
                    'case': 'c',
                    'irrep': 'E3hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/33',
                    'partner': 'E3hp'
                },
                {
                    'case': 'c',
                    'irrep': 'E5hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/34',
                    'partner': 'E5hp'
                },
                {
                    'case': 'c',
                    'irrep': 'E7hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/35',
                    'partner': 'E7hp'
                },
                {
                    'case': 'c',
                    'irrep': 'E9hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/36',
                    'partner': 'E9hp'
                },
                {
                    'case': 'c',
                    'irrep': 'E11hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/37',
                    'partner': 'E11hp'
                },
                {
                    'case': 'c',
                    'irrep': 'E13hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/38',
                    'partner': 'E13hp'
                },
                {
                    'case': 'c',
                    'irrep': 'E15hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/39',
                    'partner': 'E15hp'
                },
                {
                    'case': 'c',
                    'irrep': 'E17hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/40',
                    'partner': 'E17hp'
                },
                {
                    'case': 'c',
                    'irrep': 'E19hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/41',
                    'partner': 'E19hp'
                },
                {
                    'case': 'c',
                    'irrep': 'E21hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/42',
                    'partner': 'E21hp'
                }
            ]
        },
        'molien': 'double/2C11h#/invariants/molien',
        'two_vectors': 'magnetic/C11h-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/C11h-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2C11h-1p.json.gz',
        'levels': [
            {
                'blocks': ['E1hp', 'E1hpp'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': 'E1hp',
                'operators': {
                    'even': [{'corepresentation': 'Ap', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ap', 'multiplicity': 1},
                        {'corepresentation': '1E1pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 3, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 0, 3]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 3]}
                }
            },
            {
                'blocks': ['E3hp', 'E3hpp'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': 'E3hp',
                'operators': {
                    'even': [{'corepresentation': 'Ap', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ap', 'multiplicity': 1},
                        {'corepresentation': '1E3pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 0, 3]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1, 0, 2, 0, 0, 0, 0, 2, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 2, 0, 0, 0, 0, 2, 0, 1]}
                }
            },
            {
                'blocks': ['E5hp', 'E5hpp'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': 'E5hp',
                'operators': {
                    'even': [{'corepresentation': 'Ap', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ap', 'multiplicity': 1},
                        {'corepresentation': '1E5pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 1]}
                }
            },
            {
                'blocks': ['E7hp', 'E7hpp'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': 'E7hp',
                'operators': {
                    'even': [{'corepresentation': 'Ap', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ap', 'multiplicity': 1},
                        {'corepresentation': '1E4pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 2]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 2, 0, 0, 2, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 2, 0, 0, 2, 0, 0, 1]}
                }
            },
            {
                'blocks': ['E9hp', 'E9hpp'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': 'E9hp',
                'operators': {
                    'even': [{'corepresentation': 'Ap', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ap', 'multiplicity': 1},
                        {'corepresentation': '1E2pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1, 2], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 2, 1, 2]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 2, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1, 2, 0, 0, 0, 0, 0, 0, 2, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [1, 0, 0, 2, 0, 0, 0, 0, 0, 0, 2, 1]}
                }
            },
            {
                'blocks': ['E11hp', 'E11hpp'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': 'E11hp',
                'operators': {
                    'even': [{'corepresentation': 'Ap', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ap', 'multiplicity': 1},
                        {'corepresentation': 'App', 'multiplicity': 2}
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
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [2, 1, 2, 1, 2]},
                    'magnetic-toroidal': {'count': [1, 2, 1, 2, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2]}
                }
            },
            {
                'blocks': ['E13hp', 'E13hpp'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': 'E13hp',
                'operators': {
                    'even': [{'corepresentation': 'Ap', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ap', 'multiplicity': 1},
                        {'corepresentation': '1E2pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1, 2], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 2, 1, 2]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 2, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1, 2, 0, 0, 0, 0, 0, 0, 2, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [1, 0, 0, 2, 0, 0, 0, 0, 0, 0, 2, 1]}
                }
            },
            {
                'blocks': ['E15hp', 'E15hpp'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': 'E15hp',
                'operators': {
                    'even': [{'corepresentation': 'Ap', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ap', 'multiplicity': 1},
                        {'corepresentation': '1E4pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 2]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 2, 0, 0, 2, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 2, 0, 0, 2, 0, 0, 1]}
                }
            },
            {
                'blocks': ['E17hp', 'E17hpp'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': 'E17hp',
                'operators': {
                    'even': [{'corepresentation': 'Ap', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ap', 'multiplicity': 1},
                        {'corepresentation': '1E5pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 1]}
                }
            },
            {
                'blocks': ['E19hp', 'E19hpp'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': 'E19hp',
                'operators': {
                    'even': [{'corepresentation': 'Ap', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ap', 'multiplicity': 1},
                        {'corepresentation': '1E3pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 0, 3]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1, 0, 2, 0, 0, 0, 0, 2, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 2, 0, 0, 0, 0, 2, 0, 1]}
                }
            },
            {
                'blocks': ['E21hp', 'E21hpp'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': 'E21hp',
                'operators': {
                    'even': [{'corepresentation': 'Ap', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ap', 'multiplicity': 1},
                        {'corepresentation': '1E1pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 3, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 0, 3]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 3]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'even': [{'corepresentation': 'Ap', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ap', 'multiplicity': 1},
                        {'corepresentation': '1E1pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 3, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 0, 3]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 3]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ap', 'multiplicity': 2},
                        {'corepresentation': '1E2p', 'multiplicity': 1},
                        {'corepresentation': '1E1pp', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'Ap', 'multiplicity': 2},
                        {'corepresentation': '1E2p', 'multiplicity': 1},
                        {'corepresentation': '1E1pp', 'multiplicity': 2},
                        {'corepresentation': '1E3pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 6,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 0, 6, 0, 6]},
                    'electric-toroidal': {'count': [0, 4, 0, 6, 0]},
                    'magnetic': {'count': [0, 6, 0, 10, 0]},
                    'magnetic-toroidal': {'count': [2, 0, 8, 0, 10]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [2, 0, 4, 0, 0, 0, 0, 0, 0, 2, 0, 4]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 4, 0, 2, 0, 0, 0, 0, 0, 0, 4, 0, 2]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 6, 0, 4, 0, 0, 0, 0, 2, 0, 6, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [2, 0, 6, 0, 2, 0, 0, 0, 0, 4, 0, 6]}
                }
            }
        ]
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'spin_orbitals': 'double/2C11h#/spin_orbitals',
    'subduction_corepresentations': {
        'g': [
            {
                'E11hp': 0,
                'E13hp': 0,
                'E15hp': 0,
                'E17hp': 0,
                'E19hp': 0,
                'E1hp': 1,
                'E21hp': 0,
                'E3hp': 0,
                'E5hp': 0,
                'E7hp': 0,
                'E9hp': 0
            },
            {
                'E11hp': 0,
                'E13hp': 0,
                'E15hp': 0,
                'E17hp': 0,
                'E19hp': 0,
                'E1hp': 1,
                'E21hp': 0,
                'E3hp': 1,
                'E5hp': 0,
                'E7hp': 0,
                'E9hp': 0
            },
            {
                'E11hp': 0,
                'E13hp': 0,
                'E15hp': 0,
                'E17hp': 0,
                'E19hp': 0,
                'E1hp': 1,
                'E21hp': 0,
                'E3hp': 1,
                'E5hp': 1,
                'E7hp': 0,
                'E9hp': 0
            },
            {
                'E11hp': 0,
                'E13hp': 0,
                'E15hp': 0,
                'E17hp': 0,
                'E19hp': 0,
                'E1hp': 1,
                'E21hp': 0,
                'E3hp': 1,
                'E5hp': 1,
                'E7hp': 1,
                'E9hp': 0
            },
            {
                'E11hp': 0,
                'E13hp': 0,
                'E15hp': 0,
                'E17hp': 0,
                'E19hp': 0,
                'E1hp': 1,
                'E21hp': 0,
                'E3hp': 1,
                'E5hp': 1,
                'E7hp': 1,
                'E9hp': 1
            },
            {
                'E11hp': 1,
                'E13hp': 0,
                'E15hp': 0,
                'E17hp': 0,
                'E19hp': 0,
                'E1hp': 1,
                'E21hp': 0,
                'E3hp': 1,
                'E5hp': 1,
                'E7hp': 1,
                'E9hp': 1
            },
            {
                'E11hp': 1,
                'E13hp': 1,
                'E15hp': 0,
                'E17hp': 0,
                'E19hp': 0,
                'E1hp': 1,
                'E21hp': 0,
                'E3hp': 1,
                'E5hp': 1,
                'E7hp': 1,
                'E9hp': 1
            }
        ],
        'twoJ_max': 13,
        'u': [
            {
                'E11hp': 0,
                'E13hp': 0,
                'E15hp': 0,
                'E17hp': 0,
                'E19hp': 0,
                'E1hp': 0,
                'E21hp': 1,
                'E3hp': 0,
                'E5hp': 0,
                'E7hp': 0,
                'E9hp': 0
            },
            {
                'E11hp': 0,
                'E13hp': 0,
                'E15hp': 0,
                'E17hp': 0,
                'E19hp': 1,
                'E1hp': 0,
                'E21hp': 1,
                'E3hp': 0,
                'E5hp': 0,
                'E7hp': 0,
                'E9hp': 0
            },
            {
                'E11hp': 0,
                'E13hp': 0,
                'E15hp': 0,
                'E17hp': 1,
                'E19hp': 1,
                'E1hp': 0,
                'E21hp': 1,
                'E3hp': 0,
                'E5hp': 0,
                'E7hp': 0,
                'E9hp': 0
            },
            {
                'E11hp': 0,
                'E13hp': 0,
                'E15hp': 1,
                'E17hp': 1,
                'E19hp': 1,
                'E1hp': 0,
                'E21hp': 1,
                'E3hp': 0,
                'E5hp': 0,
                'E7hp': 0,
                'E9hp': 0
            },
            {
                'E11hp': 0,
                'E13hp': 1,
                'E15hp': 1,
                'E17hp': 1,
                'E19hp': 1,
                'E1hp': 0,
                'E21hp': 1,
                'E3hp': 0,
                'E5hp': 0,
                'E7hp': 0,
                'E9hp': 0
            },
            {
                'E11hp': 1,
                'E13hp': 1,
                'E15hp': 1,
                'E17hp': 1,
                'E19hp': 1,
                'E1hp': 0,
                'E21hp': 1,
                'E3hp': 0,
                'E5hp': 0,
                'E7hp': 0,
                'E9hp': 0
            },
            {
                'E11hp': 1,
                'E13hp': 1,
                'E15hp': 1,
                'E17hp': 1,
                'E19hp': 1,
                'E1hp': 0,
                'E21hp': 1,
                'E3hp': 0,
                'E5hp': 0,
                'E7hp': 0,
                'E9hp': 1
            }
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/C11h-1p#/subgroup_lattice',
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
                'node': 'n03',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic-double/2C1-1p#',
                'symbol': "2C_11'"
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n04', 'n05', 'n06'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n08',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n15',
                'order': 11,
                'record': 'double/C11#',
                'symbol': 'C_11'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01', 'n08'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n15',
                'order': 22,
                'record': 'double/2C11#',
                'symbol': '2C_11'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n02', 'n08'],
                'id': 'n10',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n15',
                'order': 22,
                'record': 'magnetic-double/C11h-C11#',
                'symbol': 'C_11h(C_11)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n03', 'n08'],
                'id': 'n11',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n15',
                'order': 22,
                'record': 'magnetic-double/C11h-C11#',
                'symbol': 'C_11h(C_11)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n04', 'n09'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n15',
                'order': 44,
                'record': 'double/2C11h#',
                'symbol': '2C_11h'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n05', 'n09'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n15',
                'order': 44,
                'record': 'magnetic-double/2C11-1p#',
                'symbol': "2C_111'"
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n06', 'n09', 'n10', 'n11'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n15',
                'order': 44,
                'record': 'magnetic-double/2C11h-C11#',
                'symbol': '2C_11h(C_11)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n07', 'n12', 'n13', 'n14'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n15',
                'order': 88,
                'record': 'magnetic-double/2C11h-1p#',
                'symbol': "2C_11h1'"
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
            'symmetrized_cube': [
                {'corepresentation': 'E3hp', 'multiplicity': 1},
                {'corepresentation': 'E9hp', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ap', 'multiplicity': 1},
                {'corepresentation': '1E3pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ap', 'multiplicity': 1}],
            'corepresentation': 'E5hp',
            'symmetrized_cube': [
                {'corepresentation': 'E5hp', 'multiplicity': 1},
                {'corepresentation': 'E15hp', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ap', 'multiplicity': 1},
                {'corepresentation': '1E5pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ap', 'multiplicity': 1}],
            'corepresentation': 'E7hp',
            'symmetrized_cube': [
                {'corepresentation': 'E7hp', 'multiplicity': 1},
                {'corepresentation': 'E21hp', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ap', 'multiplicity': 1},
                {'corepresentation': '1E4pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ap', 'multiplicity': 1}],
            'corepresentation': 'E9hp',
            'symmetrized_cube': [
                {'corepresentation': 'E9hp', 'multiplicity': 1},
                {'corepresentation': 'E17hp', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ap', 'multiplicity': 1},
                {'corepresentation': '1E2pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ap', 'multiplicity': 1}],
            'corepresentation': 'E11hp',
            'symmetrized_cube': [{'corepresentation': 'E11hp', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'Ap', 'multiplicity': 1},
                {'corepresentation': 'App', 'multiplicity': 2}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ap', 'multiplicity': 1}],
            'corepresentation': 'E13hp',
            'symmetrized_cube': [
                {'corepresentation': 'E5hp', 'multiplicity': 1},
                {'corepresentation': 'E13hp', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ap', 'multiplicity': 1},
                {'corepresentation': '1E2pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ap', 'multiplicity': 1}],
            'corepresentation': 'E15hp',
            'symmetrized_cube': [
                {'corepresentation': 'E1hp', 'multiplicity': 1},
                {'corepresentation': 'E15hp', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ap', 'multiplicity': 1},
                {'corepresentation': '1E4pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ap', 'multiplicity': 1}],
            'corepresentation': 'E17hp',
            'symmetrized_cube': [
                {'corepresentation': 'E7hp', 'multiplicity': 1},
                {'corepresentation': 'E17hp', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ap', 'multiplicity': 1},
                {'corepresentation': '1E5pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ap', 'multiplicity': 1}],
            'corepresentation': 'E19hp',
            'symmetrized_cube': [
                {'corepresentation': 'E13hp', 'multiplicity': 1},
                {'corepresentation': 'E19hp', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ap', 'multiplicity': 1},
                {'corepresentation': '1E3pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ap', 'multiplicity': 1}],
            'corepresentation': 'E21hp',
            'symmetrized_cube': [
                {'corepresentation': 'E19hp', 'multiplicity': 1},
                {'corepresentation': 'E21hp', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ap', 'multiplicity': 1},
                {'corepresentation': '1E1pp', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2C11h#/character_table/irreps',
    'vector_corepresentations': 'magnetic/C11h-1p#/corepresentations',
    'vector_products': 'magnetic/C11h-1p#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 12, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 12, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 0, '1,3': 16, '2,1': 0, '2,2': 8, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1hp',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 6, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 6, '1,3': 6, '2,1': 6, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 6, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 10, '2,1': 0, '2,2': 8, '3,1': 10},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E3hp',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 1, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E5hp',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 1, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 2, '2,1': 0, '2,2': 8, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E7hp',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 1, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 8, '2,1': 0, '2,2': 8, '3,1': 8},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E9hp',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 6, '1,2': 4, '1,3': 12, '2,1': 0, '2,2': 8, '3,1': 12},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 8, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 8, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E11hp',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 8, '2,1': 0, '2,2': 8, '3,1': 8},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E13hp',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 2, '2,1': 0, '2,2': 8, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E15hp',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 1, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E17hp',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 1, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 6, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 6, '1,3': 6, '2,1': 6, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 6, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 10, '2,1': 0, '2,2': 8, '3,1': 10},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E19hp',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 1, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 12, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 12, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 0, '1,3': 16, '2,1': 0, '2,2': 8, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E21hp',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 12, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 12, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 0, '1,3': 16, '2,1': 0, '2,2': 8, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 30, '1,3': 0, '2,1': 0, '2,2': 38, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 30, '1,3': 30, '2,1': 30, '2,2': 38, '3,1': 30},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 30, '2,2': 38, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 16, '1,2': 0, '1,3': 44, '2,1': 0, '2,2': 38, '3,1': 44},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 22],
                    'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [2, 6, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 6, 4, 2]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [2, 0, 4, 0, 0, 0, 0, 0, 0, 2, 0, 4]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [2, 0, 4, 0, 0, 0, 0, 0, 0, 4, 0, 8, 0, 6, 0, 2, 0, 0, 0, 0, 2, 0, 4]
                }
            }
        }
    ]
}
