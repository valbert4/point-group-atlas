# 2C9v-1p (2C_9v1'): data/json/2C9v-1p.json as a Python dict of SymPy values.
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
            'inverse_class': 'bC9',
            'power_map': 'bC92'
        },
        {
            'ambivalent': False,
            'class': 'bC9',
            'element_order': 36,
            'inverse_class': 'C9',
            'power_map': 'bC92'
        },
        {
            'ambivalent': False,
            'class': 'C92',
            'element_order': 36,
            'inverse_class': 'bC92',
            'power_map': 'bC94'
        },
        {
            'ambivalent': False,
            'class': 'bC92',
            'element_order': 36,
            'inverse_class': 'C92',
            'power_map': 'bC94'
        },
        {
            'ambivalent': False,
            'class': 'C3',
            'element_order': 12,
            'inverse_class': 'bC3',
            'power_map': 'C3'
        },
        {
            'ambivalent': False,
            'class': 'bC3',
            'element_order': 12,
            'inverse_class': 'C3',
            'power_map': 'C3'
        },
        {
            'ambivalent': False,
            'class': 'C94',
            'element_order': 36,
            'inverse_class': 'bC94',
            'power_map': 'C9'
        },
        {
            'ambivalent': False,
            'class': 'bC94',
            'element_order': 36,
            'inverse_class': 'C94',
            'power_map': 'C9'
        },
        {
            'ambivalent': True,
            'class': 'sv',
            'element_order': 2,
            'inverse_class': 'sv',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'bsv',
            'element_order': 2,
            'inverse_class': 'bsv',
            'power_map': 'E'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A1', 'A2', 'E1', 'E2', 'E3', 'E4', 'E1h', 'E3h', 'E5h', 'E7h', '1E9h'],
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
                        'pointer': 'double/2C9v#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/4/couplings/0',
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
                        'phase': 'i',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': '1E9h',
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
                'a': 'E1',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/12/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/13/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/14/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/15/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': '1E9h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 2, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': Rational(-1,1), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'E7h',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(-1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/18/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/19/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/20/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/21/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': '1E9h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 2, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': Rational(-1,1), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'E5h',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(-1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/24/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/25/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/26/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/27/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': '1E9h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 2, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': Rational(-1,1), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'E3h',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(-1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'E4',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/30/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/31/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/32/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/33/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4',
                'b': '1E9h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 2, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': Rational(-1,1), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'E1h',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(-1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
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
                        'pointer': 'double/2C9v#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/36/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/36/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/37/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/38/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/39/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': '1E9h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E4',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 2, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': Rational(1,1), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'E4',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/42/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/42/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/43/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/44/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': '1E9h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E3',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 2, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': Rational(1,1), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'E3',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/47/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/47/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/48/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': '1E9h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 2, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': Rational(1,1), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'E2',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/51/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9v#/clebsch_gordan/products/51/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': '1E9h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 2, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': Rational(1,1), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'E1',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '1E9h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1',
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
                        'c': 'A1',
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
                        'c': 'A2',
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
                        'c': 'A2',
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
        'characters': [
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                Rational(0,1)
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
                Rational(1,1),
                Rational(0,1)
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
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                Rational(0,1)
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
                (Rational(-1,1)*exp(2*pi*I*Rational(4,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                Rational(0,1)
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
                Rational(0,1)
            ]
        ],
        'classes': [
            ['E'],
            ['bE'],
            ['C9'],
            ['bC9'],
            ['C92'],
            ['bC92'],
            ['C3'],
            ['bC3'],
            ['C94'],
            ['bC94'],
            ['sv', 'bsv']
        ],
        'rows': [['E1h'], ['E3h'], ['E5h'], ['E7h'], ['1E9h', '2E9h']]
    },
    'corepresentations': [
        {
            'N': 'double/2C9v#/clebsch_gordan/products/36/couplings/0',
            'case': 'a',
            'irrep': 'E1h'
        },
        {
            'N': 'double/2C9v#/clebsch_gordan/products/42/couplings/0',
            'case': 'a',
            'irrep': 'E3h'
        },
        {
            'N': 'double/2C9v#/clebsch_gordan/products/47/couplings/0',
            'case': 'a',
            'irrep': 'E5h'
        },
        {
            'N': 'double/2C9v#/clebsch_gordan/products/51/couplings/0',
            'case': 'a',
            'irrep': 'E7h'
        },
        {'case': 'c', 'irrep': '1E9h', 'partner': '2E9h'}
    ],
    'fusion': {
        'corepresentations': ['A1', 'A2', 'E1', 'E2', 'E3', 'E4', 'E1h', 'E3h', 'E5h', 'E7h', '1E9h'],
        'products': [
            {'a': 'A1', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'E3h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'E5h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'E7h', 'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]},
            {
                'a': 'A1',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {'a': 'A2', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E3h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E5h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E7h', 'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]},
            {
                'a': 'A2',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': 'E1',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': '1E9h', 'multiplicity': 1}
                ]
            },
            {'a': 'E1', 'b': '1E9h', 'terms': [{'corepresentation': 'E7h', 'multiplicity': 2}]},
            {
                'a': 'E2',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': '1E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {'a': 'E2', 'b': '1E9h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 2}]},
            {
                'a': 'E3',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': '1E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {'a': 'E3', 'b': '1E9h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 2}]},
            {
                'a': 'E4',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': '1E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E3h', 'multiplicity': 1}
                ]
            },
            {'a': 'E4', 'b': '1E9h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 2}]},
            {
                'a': 'E1h',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E1', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E2', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E3', 'multiplicity': 1},
                    {'corepresentation': 'E4', 'multiplicity': 1}
                ]
            },
            {'a': 'E1h', 'b': '1E9h', 'terms': [{'corepresentation': 'E4', 'multiplicity': 2}]},
            {
                'a': 'E3h',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E4', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E4', 'multiplicity': 1}
                ]
            },
            {'a': 'E3h', 'b': '1E9h', 'terms': [{'corepresentation': 'E3', 'multiplicity': 2}]},
            {
                'a': 'E5h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E4', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
            {'a': 'E5h', 'b': '1E9h', 'terms': [{'corepresentation': 'E2', 'multiplicity': 2}]},
            {
                'a': 'E7h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E2', 'multiplicity': 1}
                ]
            },
            {'a': 'E7h', 'b': '1E9h', 'terms': [{'corepresentation': 'E1', 'multiplicity': 2}]},
            {
                'a': '1E9h',
                'b': '1E9h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 2},
                    {'corepresentation': 'A2', 'multiplicity': 2}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2C9v#',
        'abstract_type': 'Z_4 x Dih(18)',
        'centralizer': {'normalizer_index': 36, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/C9v-1p#',
        'gap_smallgroup_id': [72, 5],
        'hermann_mauguin': "^d9m1'",
        'magnetic_type': 'II',
        'normalizer': {'index': 4, 'symbol': "2D_18h1'"},
        'symbol': "2C_9v1'",
        'symmetry_number': 'rotation/C9v#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 18},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 20}
            ],
            'real_form': 'non-split',
            'relation': {
                'degree': 40,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(1,1)},
                    {'exponents': [1, 2, 0], 'value': Rational(-1,1)},
                    {'exponents': [10, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2C9v#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 2
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 18
                        }
                    ],
                    'irrep': 'A2',
                    'module': 'double/2C9v#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'c',
                    'irrep': '1E9h',
                    'module': 'double/2C9v#/invariants/binary/semi_invariants/1',
                    'partner': '2E9h'
                },
                {
                    'case': 'c',
                    'irrep': '2E9h',
                    'module': 'double/2C9v#/invariants/binary/semi_invariants/2',
                    'partner': '1E9h'
                }
            ]
        },
        'molien': 'double/2C9v#/invariants/molien',
        'two_vectors': 'magnetic/C9v-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/C9v-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2C9v-1p.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E1h',
                'operators': {
                    'even': [{'corepresentation': 'A1', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 1},
                        {'corepresentation': 'E1', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 2, 2, 2, 2]},
                    'magnetic-toroidal': {'count': [0, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 9], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E3h',
                'operators': {
                    'even': [{'corepresentation': 'A1', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 1},
                        {'corepresentation': 'E3', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 2, 2]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 3], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [1, 3], 'numerator': [0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E5h',
                'operators': {
                    'even': [{'corepresentation': 'A1', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 1},
                        {'corepresentation': 'E4', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 2]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [1, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 9], 'numerator': [1, 0, 0, 0, 1, 1]},
                    'magnetic-toroidal': {'denominator': [1, 9], 'numerator': [0, 0, 0, 0, 1, 1, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E7h',
                'operators': {
                    'even': [{'corepresentation': 'A1', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 1},
                        {'corepresentation': 'E2', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 2, 2, 2]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 9], 'numerator': [1, 0, 1, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 9], 'numerator': [0, 0, 1, 0, 0, 0, 0, 1, 0, 1]}
                }
            },
            {
                'blocks': ['1E9h', '2E9h'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': '1E9h',
                'operators': {
                    'even': [{'corepresentation': 'A1', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A1', 'multiplicity': 1},
                        {'corepresentation': 'A2', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'dipolar': 2,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 2,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [2, 2, 2, 2, 2]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 9], 'numerator': [2, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'even': [{'corepresentation': 'A1', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 1},
                        {'corepresentation': 'E1', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 2, 2, 2, 2]},
                    'magnetic-toroidal': {'count': [0, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 9], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1, 1]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1', 'multiplicity': 2},
                        {'corepresentation': 'E1', 'multiplicity': 1},
                        {'corepresentation': 'E2', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 2},
                        {'corepresentation': 'E1', 'multiplicity': 2},
                        {'corepresentation': 'E2', 'multiplicity': 1},
                        {'corepresentation': 'E3', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 6,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 3, 4, 4, 4]},
                    'electric-toroidal': {'count': [0, 1, 2, 2, 2]},
                    'magnetic': {'count': [2, 4, 5, 6, 6]},
                    'magnetic-toroidal': {'count': [0, 2, 3, 4, 4]}
                },
                'series': {
                    'electric': {'denominator': [1, 9], 'numerator': [2, 1, 1, 0, 0, 0, 0, 1, 1]},
                    'electric-toroidal': {'denominator': [1, 9], 'numerator': [0, 1, 1, 0, 0, 0, 0, 1, 1, 2]},
                    'magnetic': {'denominator': [1, 9], 'numerator': [2, 2, 1, 1, 0, 0, 1, 1, 2]},
                    'magnetic-toroidal': {'denominator': [1, 9], 'numerator': [0, 2, 1, 1, 0, 0, 1, 1, 2, 2]}
                }
            }
        ]
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'spin_orbitals': 'double/2C9v#/spin_orbitals',
    'subduction_corepresentations': {
        'g': [
            {'1E9h': 0, 'E1h': 1, 'E3h': 0, 'E5h': 0, 'E7h': 0},
            {'1E9h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 0, 'E7h': 0},
            {'1E9h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 0},
            {'1E9h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1},
            {'1E9h': 1, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1},
            {'1E9h': 1, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 2},
            {'1E9h': 1, 'E1h': 1, 'E3h': 1, 'E5h': 2, 'E7h': 2}
        ],
        'twoJ_max': 13,
        'u': [
            {'1E9h': 0, 'E1h': 1, 'E3h': 0, 'E5h': 0, 'E7h': 0},
            {'1E9h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 0, 'E7h': 0},
            {'1E9h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 0},
            {'1E9h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1},
            {'1E9h': 1, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1},
            {'1E9h': 1, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 2},
            {'1E9h': 1, 'E1h': 1, 'E3h': 1, 'E5h': 2, 'E7h': 2}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/C9v-1p#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n23',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n23',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n23',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n23',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n11',
                'class_size': 9,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n11',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n11',
                'class_size': 9,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n11',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n21',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n23',
                'order': 3,
                'record': 'double/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n11',
                'class_size': 9,
                'covers': ['n01'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n11',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n23',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n23',
                'order': 4,
                'record': 'magnetic-double/2C1-1p#',
                'symbol': "2C_11'"
            },
            {
                'centralizer': 'n11',
                'class_size': 9,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n11',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n21',
                'class_size': 1,
                'covers': ['n01', 'n04'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n23',
                'order': 6,
                'record': 'double/2C3#',
                'symbol': '2C_3'
            },
            {
                'centralizer': 'n06',
                'class_size': 3,
                'covers': ['n02', 'n04'],
                'id': 'n09',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n19',
                'order': 6,
                'record': 'magnetic-double/C3v-C3#',
                'symbol': 'C_3v(C_3)'
            },
            {
                'centralizer': 'n06',
                'class_size': 3,
                'covers': ['n03', 'n04'],
                'id': 'n10',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n19',
                'order': 6,
                'record': 'magnetic-double/C3v-C3#',
                'symbol': 'C_3v(C_3)'
            },
            {
                'centralizer': 'n11',
                'class_size': 9,
                'covers': ['n05', 'n06', 'n07'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n11',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
            },
            {
                'centralizer': 'n21',
                'class_size': 1,
                'covers': ['n04'],
                'id': 'n12',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n23',
                'order': 9,
                'record': 'double/C9#',
                'symbol': 'C_9'
            },
            {
                'centralizer': 'n06',
                'class_size': 3,
                'covers': ['n05', 'n08'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n19',
                'order': 12,
                'record': 'double/2C3v#',
                'symbol': '2C_3v'
            },
            {
                'centralizer': 'n21',
                'class_size': 1,
                'covers': ['n06', 'n08'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n23',
                'order': 12,
                'record': 'magnetic-double/2C3-1p#',
                'symbol': "2C_31'"
            },
            {
                'centralizer': 'n06',
                'class_size': 3,
                'covers': ['n07', 'n08', 'n09', 'n10'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n19',
                'order': 12,
                'record': 'magnetic-double/2C3v-C3#',
                'symbol': '2C_3v(C_3)'
            },
            {
                'centralizer': 'n21',
                'class_size': 1,
                'covers': ['n08', 'n12'],
                'id': 'n16',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n23',
                'order': 18,
                'record': 'double/2C9#',
                'symbol': '2C_9'
            },
            {
                'centralizer': 'n06',
                'class_size': 1,
                'covers': ['n09', 'n12'],
                'id': 'n17',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': True,
                'normalizer': 'n23',
                'order': 18,
                'record': 'magnetic-double/C9v-C9#',
                'symbol': 'C_9v(C_9)'
            },
            {
                'centralizer': 'n06',
                'class_size': 1,
                'covers': ['n10', 'n12'],
                'id': 'n18',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': True,
                'normalizer': 'n23',
                'order': 18,
                'record': 'magnetic-double/C9v-C9#',
                'symbol': 'C_9v(C_9)'
            },
            {
                'centralizer': 'n06',
                'class_size': 3,
                'covers': ['n11', 'n13', 'n14', 'n15'],
                'id': 'n19',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n19',
                'order': 24,
                'record': 'magnetic-double/2C3v-1p#',
                'symbol': "2C_3v1'"
            },
            {
                'centralizer': 'n06',
                'class_size': 1,
                'covers': ['n13', 'n16'],
                'id': 'n20',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n23',
                'order': 36,
                'record': 'double/2C9v#',
                'symbol': '2C_9v'
            },
            {
                'centralizer': 'n21',
                'class_size': 1,
                'covers': ['n14', 'n16'],
                'id': 'n21',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n23',
                'order': 36,
                'record': 'magnetic-double/2C9-1p#',
                'symbol': "2C_91'"
            },
            {
                'centralizer': 'n06',
                'class_size': 1,
                'covers': ['n15', 'n16', 'n17', 'n18'],
                'id': 'n22',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': True,
                'normalizer': 'n23',
                'order': 36,
                'record': 'magnetic-double/2C9v-C9#',
                'symbol': '2C_9v(C_9)'
            },
            {
                'centralizer': 'n06',
                'class_size': 1,
                'covers': ['n19', 'n20', 'n21', 'n22'],
                'id': 'n23',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n14',
                'normal': True,
                'normalizer': 'n23',
                'order': 72,
                'record': 'magnetic-double/2C9v-1p#',
                'symbol': "2C_9v1'"
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E1h',
            'symmetrized_cube': [
                {'corepresentation': 'E1h', 'multiplicity': 1},
                {'corepresentation': 'E3h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E1', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E3h',
            'symmetrized_cube': [
                {'corepresentation': 'E3h', 'multiplicity': 1},
                {'corepresentation': '1E9h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E3', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E5h',
            'symmetrized_cube': [
                {'corepresentation': 'E3h', 'multiplicity': 1},
                {'corepresentation': 'E5h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E4', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E7h',
            'symmetrized_cube': [
                {'corepresentation': 'E3h', 'multiplicity': 1},
                {'corepresentation': 'E7h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E2', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': '1E9h',
            'symmetrized_cube': [{'corepresentation': '1E9h', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A1', 'multiplicity': 1},
                {'corepresentation': 'A2', 'multiplicity': 2}
            ]
        }
    ],
    'unitary_irreps': 'double/2C9v#/character_table/irreps',
    'vector_corepresentations': 'magnetic/C9v-1p#/corepresentations',
    'vector_products': 'magnetic/C9v-1p#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 4, '1,2': 7, '1,3': 9, '2,1': 3, '2,2': 6, '3,1': 9},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 5, '1,3': 2, '2,1': 7, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 7, '2,1': 5, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1h',
            'series': {
                'axial_even': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [1, 2, 9], 'numerator': [1]},
                'polar_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 1, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 6, '2,1': 3, '2,2': 6, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 4, '2,1': 4, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 2, '2,1': 4, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 4, '2,1': 2, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E3h',
            'series': {
                'axial_even': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1]
                },
                'polar_even': {'denominator': [1, 2, 9], 'numerator': [1]},
                'polar_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 3, '2,2': 6, '3,1': 5},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 3, '2,1': 1, '2,2': 6, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E5h',
            'series': {
                'axial_even': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 1, 0, 0, 0, 2, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1]
                },
                'polar_even': {'denominator': [1, 2, 9], 'numerator': [1]},
                'polar_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 2, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 8, '2,1': 3, '2,2': 6, '3,1': 8},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 4, '2,1': 5, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 5, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 6, '2,1': 3, '2,2': 6, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E7h',
            'series': {
                'axial_even': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [1, 2, 9], 'numerator': [1]},
                'polar_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 5, '1,2': 7, '1,3': 10, '2,1': 3, '2,2': 6, '3,1': 10},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 5, '1,3': 2, '2,1': 7, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 3, '1,3': 8, '2,1': 5, '2,2': 6, '3,1': 8},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E9h',
            'series': {
                'axial_even': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [1, 2, 9], 'numerator': [1]},
                'polar_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 4, '1,2': 7, '1,3': 9, '2,1': 3, '2,2': 6, '3,1': 9},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 5, '1,3': 2, '2,1': 7, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 7, '2,1': 5, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 9], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [1, 2, 9], 'numerator': [1]},
                'polar_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 1, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 9, '1,2': 17, '1,3': 24, '2,1': 12, '2,2': 23, '3,1': 24},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 17, '1,3': 17, '2,1': 17, '2,2': 23, '3,1': 17},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 13, '1,3': 13, '2,1': 17, '2,2': 23, '3,1': 13},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 12, '1,3': 20, '2,1': 13, '2,2': 23, '3,1': 20},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 9], 'numerator': [2, 1, 2, 1, 0, 0, 0, 1, 2, 1, 2]},
                'axial_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [2, 4, 2, 2, 0, 0, 0, 2, 2, 4, 3, 3, 1, 1, 0, 1, 1, 3, 1]
                },
                'polar_even': {'denominator': [1, 2, 9], 'numerator': [2, 1, 1, 0, 0, 0, 0, 1, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 18],
                    'numerator': [2, 2, 2, 2, 0, 0, 0, 2, 2, 4, 3, 3, 1, 1, 0, 1, 1, 3, 1, 2]
                }
            }
        }
    ]
}
