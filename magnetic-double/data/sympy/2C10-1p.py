# 2C10-1p (2C_101'): data/json/2C10-1p.json as a Python dict of SymPy values.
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
            'class': 'C5',
            'element_order': 20,
            'inverse_class': 'bC54',
            'power_map': 'bC52'
        },
        {
            'ambivalent': False,
            'class': 'bC5',
            'element_order': 20,
            'inverse_class': 'C54',
            'power_map': 'bC52'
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
            'ambivalent': False,
            'class': 'C52',
            'element_order': 20,
            'inverse_class': 'bC53',
            'power_map': 'C54'
        },
        {
            'ambivalent': False,
            'class': 'bC52',
            'element_order': 20,
            'inverse_class': 'C53',
            'power_map': 'C54'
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
            'class': 'C53',
            'element_order': 20,
            'inverse_class': 'bC52',
            'power_map': 'C5'
        },
        {
            'ambivalent': False,
            'class': 'bC53',
            'element_order': 20,
            'inverse_class': 'C52',
            'power_map': 'C5'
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
            'class': 'C54',
            'element_order': 20,
            'inverse_class': 'bC5',
            'power_map': 'bC53'
        },
        {
            'ambivalent': False,
            'class': 'bC54',
            'element_order': 20,
            'inverse_class': 'C5',
            'power_map': 'bC53'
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
        'corepresentations': ['A', 'B', '1E1', '1E2', '1E3', '1E4', '1E1h', '1E3h', '1E5h', '1E7h', '1E9h'],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C10#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/2/couplings/0',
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/4/couplings/0',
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/6/couplings/0',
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E1h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E9h',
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
                'a': 'B',
                'b': '1E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E7h',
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
                'a': 'B',
                'b': '1E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5h',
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
                'a': 'B',
                'b': '1E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3h',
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
                'a': 'B',
                'b': '1E9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/20/couplings/0',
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/22/couplings/0',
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/24/couplings/0',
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E9h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E7h',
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/40/couplings/0',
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/42/couplings/0',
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/44/couplings/0',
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/60/couplings/0',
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/62/couplings/0',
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/80/couplings/0',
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/100/couplings/0',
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/102/couplings/0',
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/104/couplings/0',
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/106/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E9h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'B',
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
                        'c': 'B',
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
                        'c': '1E4',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/119/couplings/0',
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
                        'pointer': 'double/2C10#/clebsch_gordan/products/121/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E7h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'B',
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
                        'c': 'B',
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
                        'c': '1E2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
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
                        'N': Rational(2,1),
                        'c': 'B',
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
                        'c': 'B',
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
                        'c': '1E2',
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
                        'c': '1E1',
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
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1)
            ]
        ],
        'classes': [
            ['E'],
            ['bE'],
            ['C10', 'C109'],
            ['bC10', 'bC109'],
            ['C5', 'C54'],
            ['bC5', 'bC54'],
            ['C103', 'C107'],
            ['bC103', 'bC107'],
            ['C52', 'C53'],
            ['bC52', 'bC53'],
            ['C2', 'bC2']
        ],
        'rows': [
            ['1E1h', '2E1h'],
            ['1E3h', '2E3h'],
            ['1E5h', '2E5h'],
            ['1E7h', '2E7h'],
            ['1E9h', '2E9h']
        ]
    },
    'corepresentations': [
        {'case': 'c', 'irrep': '1E1h', 'partner': '2E1h'},
        {'case': 'c', 'irrep': '1E3h', 'partner': '2E3h'},
        {'case': 'c', 'irrep': '1E5h', 'partner': '2E5h'},
        {'case': 'c', 'irrep': '1E7h', 'partner': '2E7h'},
        {'case': 'c', 'irrep': '1E9h', 'partner': '2E9h'}
    ],
    'fusion': {
        'corepresentations': ['A', 'B', '1E1', '1E2', '1E3', '1E4', '1E1h', '1E3h', '1E5h', '1E7h', '1E9h'],
        'products': [
            {'a': 'A', 'b': '1E1h', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E3h', 'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E5h', 'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E7h', 'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E9h', 'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E1h', 'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E3h', 'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E5h', 'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E7h', 'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E9h', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]},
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
                    {'corepresentation': '1E7h', 'multiplicity': 1},
                    {'corepresentation': '1E9h', 'multiplicity': 1}
                ]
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
                    {'corepresentation': '1E3h', 'multiplicity': 1},
                    {'corepresentation': '1E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2',
                'b': '1E9h',
                'terms': [
                    {'corepresentation': '1E5h', 'multiplicity': 1},
                    {'corepresentation': '1E7h', 'multiplicity': 1}
                ]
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
                    {'corepresentation': '1E1h', 'multiplicity': 1},
                    {'corepresentation': '1E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': '1E1h', 'multiplicity': 1},
                    {'corepresentation': '1E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3',
                'b': '1E9h',
                'terms': [
                    {'corepresentation': '1E3h', 'multiplicity': 1},
                    {'corepresentation': '1E5h', 'multiplicity': 1}
                ]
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
                    {'corepresentation': '1E5h', 'multiplicity': 1},
                    {'corepresentation': '1E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4',
                'b': '1E5h',
                'terms': [
                    {'corepresentation': '1E3h', 'multiplicity': 1},
                    {'corepresentation': '1E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': '1E1h', 'multiplicity': 1},
                    {'corepresentation': '1E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4',
                'b': '1E9h',
                'terms': [
                    {'corepresentation': '1E1h', 'multiplicity': 1},
                    {'corepresentation': '1E3h', 'multiplicity': 1}
                ]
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
                    {'corepresentation': 'B', 'multiplicity': 2},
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
                    {'corepresentation': 'B', 'multiplicity': 2},
                    {'corepresentation': '1E2', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3h',
                'b': '1E9h',
                'terms': [
                    {'corepresentation': '1E3', 'multiplicity': 1},
                    {'corepresentation': '1E4', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5h',
                'b': '1E5h',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': 'B', 'multiplicity': 2}
                ]
            },
            {
                'a': '1E5h',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': '1E1', 'multiplicity': 1},
                    {'corepresentation': '1E4', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5h',
                'b': '1E9h',
                'terms': [
                    {'corepresentation': '1E2', 'multiplicity': 1},
                    {'corepresentation': '1E3', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E7h',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E3', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E7h',
                'b': '1E9h',
                'terms': [
                    {'corepresentation': '1E1', 'multiplicity': 1},
                    {'corepresentation': '1E2', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E9h',
                'b': '1E9h',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E1', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2C10#',
        'abstract_type': 'Z_20 x Z_2',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/C10-1p#',
        'gap_smallgroup_id': [40, 9],
        'hermann_mauguin': "^d101'",
        'magnetic_type': 'II',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2D_infh1'"},
        'symbol': "2C_101'",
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
                    'components': [{'e': Rational(1,1), 'generator': 2}, {'e': Rational(1,1), 'generator': 3}],
                    'degree': 20
                },
                {
                    'components': [{'generator': 2, 'q': [1, 1]}, {'generator': 3, 'q': [-1, 1]}],
                    'degree': 20,
                    'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                }
            ],
            'real_form': 'non-split',
            'relation': {
                'degree': 40,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(-1,1)},
                    {'exponents': [0, 2, 0], 'value': Rational(-1,1)},
                    {'exponents': [20, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2C10#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': Rational(1,1), 'generator': 1}, {'e': Rational(1,1), 'generator': 2}],
                            'degree': 10
                        },
                        {
                            'components': [{'generator': 1, 'q': [1, 1]}, {'generator': 2, 'q': [-1, 1]}],
                            'degree': 10,
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                        }
                    ],
                    'irrep': 'B',
                    'module': 'double/2C10#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'c',
                    'irrep': '1E1',
                    'module': 'double/2C10#/invariants/binary/semi_invariants/1',
                    'partner': '2E1'
                },
                {
                    'case': 'c',
                    'irrep': '2E1',
                    'module': 'double/2C10#/invariants/binary/semi_invariants/2',
                    'partner': '1E1'
                },
                {
                    'case': 'c',
                    'irrep': '1E2',
                    'module': 'double/2C10#/invariants/binary/semi_invariants/3',
                    'partner': '2E2'
                },
                {
                    'case': 'c',
                    'irrep': '2E2',
                    'module': 'double/2C10#/invariants/binary/semi_invariants/4',
                    'partner': '1E2'
                },
                {
                    'case': 'c',
                    'irrep': '1E3',
                    'module': 'double/2C10#/invariants/binary/semi_invariants/5',
                    'partner': '2E3'
                },
                {
                    'case': 'c',
                    'irrep': '2E3',
                    'module': 'double/2C10#/invariants/binary/semi_invariants/6',
                    'partner': '1E3'
                },
                {
                    'case': 'c',
                    'irrep': '1E4',
                    'module': 'double/2C10#/invariants/binary/semi_invariants/7',
                    'partner': '2E4'
                },
                {
                    'case': 'c',
                    'irrep': '2E4',
                    'module': 'double/2C10#/invariants/binary/semi_invariants/8',
                    'partner': '1E4'
                },
                {
                    'case': 'c',
                    'irrep': '1E1h',
                    'module': 'double/2C10#/invariants/binary/semi_invariants/9',
                    'partner': '2E1h'
                },
                {
                    'case': 'c',
                    'irrep': '2E1h',
                    'module': 'double/2C10#/invariants/binary/semi_invariants/10',
                    'partner': '1E1h'
                },
                {
                    'case': 'c',
                    'irrep': '1E3h',
                    'module': 'double/2C10#/invariants/binary/semi_invariants/11',
                    'partner': '2E3h'
                },
                {
                    'case': 'c',
                    'irrep': '2E3h',
                    'module': 'double/2C10#/invariants/binary/semi_invariants/12',
                    'partner': '1E3h'
                },
                {
                    'case': 'c',
                    'irrep': '1E5h',
                    'module': 'double/2C10#/invariants/binary/semi_invariants/13',
                    'partner': '2E5h'
                },
                {
                    'case': 'c',
                    'irrep': '2E5h',
                    'module': 'double/2C10#/invariants/binary/semi_invariants/14',
                    'partner': '1E5h'
                },
                {
                    'case': 'c',
                    'irrep': '1E7h',
                    'module': 'double/2C10#/invariants/binary/semi_invariants/15',
                    'partner': '2E7h'
                },
                {
                    'case': 'c',
                    'irrep': '2E7h',
                    'module': 'double/2C10#/invariants/binary/semi_invariants/16',
                    'partner': '1E7h'
                },
                {
                    'case': 'c',
                    'irrep': '1E9h',
                    'module': 'double/2C10#/invariants/binary/semi_invariants/17',
                    'partner': '2E9h'
                },
                {
                    'case': 'c',
                    'irrep': '2E9h',
                    'module': 'double/2C10#/invariants/binary/semi_invariants/18',
                    'partner': '1E9h'
                }
            ]
        },
        'molien': 'double/2C10#/invariants/molien',
        'two_vectors': 'magnetic/C10-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/C10-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2C10-1p.json.gz',
        'levels': [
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
                    'electric': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 10], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1]},
                    'magnetic-toroidal': {'denominator': [1, 10], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1]}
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
                    'electric': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 10], 'numerator': [1, 0, 0, 2, 0, 0, 0, 2, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 10], 'numerator': [1, 0, 0, 2, 0, 0, 0, 2, 0, 0, 1]}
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
                        {'corepresentation': 'B', 'multiplicity': 2}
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
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 0, 4, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 0, 4, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 10], 'numerator': [1, 0, 0, 2, 0, 0, 0, 2, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 10], 'numerator': [1, 0, 0, 2, 0, 0, 0, 2, 0, 0, 1]}
                }
            },
            {
                'blocks': ['1E9h', '2E9h'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': '1E9h',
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
                    'electric': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 10], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1]},
                    'magnetic-toroidal': {'denominator': [1, 10], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1]}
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
                    'electric': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 10], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1]},
                    'magnetic-toroidal': {'denominator': [1, 10], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1]}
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
                    'electric': {'denominator': [1, 10], 'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 2, 2, 2]},
                    'electric-toroidal': {'denominator': [1, 10], 'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 2, 2, 2]},
                    'magnetic': {'denominator': [1, 10], 'numerator': [2, 4, 2, 2, 0, 0, 0, 2, 2, 4, 2]},
                    'magnetic-toroidal': {'denominator': [1, 10], 'numerator': [2, 4, 2, 2, 0, 0, 0, 2, 2, 4, 2]}
                }
            }
        ]
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'spin_orbitals': 'double/2C10#/spin_orbitals',
    'subduction_corepresentations': {
        'g': [
            {'1E1h': 1, '1E3h': 0, '1E5h': 0, '1E7h': 0, '1E9h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 0, '1E7h': 0, '1E9h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 0, '1E9h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1, '1E9h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1, '1E9h': 1},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1, '1E9h': 2},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 2, '1E9h': 2}
        ],
        'twoJ_max': 13,
        'u': [
            {'1E1h': 1, '1E3h': 0, '1E5h': 0, '1E7h': 0, '1E9h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 0, '1E7h': 0, '1E9h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 0, '1E9h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1, '1E9h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1, '1E9h': 1},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1, '1E9h': 2},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 2, '1E9h': 2}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/C10-1p#/subgroup_lattice',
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
                'node': 'n03',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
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
                'record': 'double/2C2#',
                'symbol': '2C_2'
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
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n07',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n15',
                'order': 5,
                'record': 'double/C5#',
                'symbol': 'C_5'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n04', 'n05', 'n06'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01', 'n07'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n15',
                'order': 10,
                'record': 'double/2C5#',
                'symbol': '2C_5'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n02', 'n07'],
                'id': 'n10',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n15',
                'order': 10,
                'record': 'magnetic-double/C10-C5#',
                'symbol': 'C_10(C_5)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n03', 'n07'],
                'id': 'n11',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n15',
                'order': 10,
                'record': 'magnetic-double/C10-C5#',
                'symbol': 'C_10(C_5)'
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
                'order': 20,
                'record': 'double/2C10#',
                'symbol': '2C_10'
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
                'order': 20,
                'record': 'magnetic-double/2C5-1p#',
                'symbol': "2C_51'"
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
                'order': 20,
                'record': 'magnetic-double/2C10-C5#',
                'symbol': '2C_10(C_5)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n08', 'n12', 'n13', 'n14'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n15',
                'order': 40,
                'record': 'magnetic-double/2C10-1p#',
                'symbol': "2C_101'"
            }
        ]
    },
    'symmetrized_powers': [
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
            'symmetrized_cube': [{'corepresentation': '1E5h', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': 'B', 'multiplicity': 2}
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
                {'corepresentation': '1E3', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1E9h',
            'symmetrized_cube': [
                {'corepresentation': '1E7h', 'multiplicity': 1},
                {'corepresentation': '1E9h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E1', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2C10#/character_table/irreps',
    'vector_corepresentations': 'magnetic/C10-1p#/corepresentations',
    'vector_products': 'magnetic/C10-1p#/fusion',
    'vector_series': [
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
                'axial_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]},
                'polar_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]}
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
                'axial_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 2, 0, 0, 0, 2, 0, 0, 1, 1]},
                'polar_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 2, 0, 0, 0, 2, 0, 0, 1, 1]}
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
                'axial_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 0, 0, 4, 0, 0, 0, 0, 1, 1]},
                'polar_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 0, 0, 4, 0, 0, 0, 0, 1, 1]}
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
            'level': '1E7h',
            'series': {
                'axial_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 2, 0, 0, 0, 2, 0, 0, 1, 1]},
                'polar_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 2, 0, 0, 0, 2, 0, 0, 1, 1]}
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
            'level': '1E9h',
            'series': {
                'axial_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]},
                'polar_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]}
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
                'axial_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]},
                'polar_even': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]}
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
                'axial_even': {'denominator': [1, 2, 10], 'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 2, 2, 2]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [2, 6, 4, 4, 0, 0, 0, 2, 2, 6, 4, 2]},
                'polar_even': {'denominator': [1, 2, 10], 'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 2, 2, 2]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [2, 6, 4, 4, 0, 0, 0, 2, 2, 6, 4, 2]}
            }
        }
    ]
}
