# 2D10h-D5h (2D_10h(D_5h)): data/json/2D10h-D5h.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': False,
            'class': 'C10',
            'element_order': 10,
            'inverse_class': 'bC10',
            'power_map': 'bC5'
        },
        {
            'ambivalent': False,
            'class': 'bC10',
            'element_order': 10,
            'inverse_class': 'C10',
            'power_map': 'bC5'
        },
        {
            'ambivalent': False,
            'class': 'C103',
            'element_order': 10,
            'inverse_class': 'bC103',
            'power_map': 'C52'
        },
        {
            'ambivalent': False,
            'class': 'bC103',
            'element_order': 10,
            'inverse_class': 'C103',
            'power_map': 'C52'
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
            'class': 'C2p',
            'element_order': 2,
            'inverse_class': 'C2p',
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
            'ambivalent': False,
            'class': 'S10',
            'element_order': 20,
            'inverse_class': 'bS10',
            'power_map': 'C5'
        },
        {
            'ambivalent': False,
            'class': 'bS10',
            'element_order': 20,
            'inverse_class': 'S10',
            'power_map': 'C5'
        },
        {
            'ambivalent': False,
            'class': 'S103',
            'element_order': 20,
            'inverse_class': 'bS103',
            'power_map': 'bC52'
        },
        {
            'ambivalent': False,
            'class': 'bS103',
            'element_order': 20,
            'inverse_class': 'S103',
            'power_map': 'bC52'
        },
        {
            'ambivalent': True,
            'class': 'sv',
            'element_order': 2,
            'inverse_class': 'sv',
            'power_map': 'E'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A1p', 'A2p', 'E1p', 'E2p', 'A1pp', 'A2pp', 'E1pp', 'E2pp', 'E1h', 'E3h', 'E5h', 'E7h', 'E9h'],
        'kind': 'table',
        'products': [
            {
                'a': 'A1p',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': (Rational(3,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 2,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 1,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(3,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 1,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 2,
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
                'a': 'E1p',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': (Rational(3,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/12/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(3,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/15/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': (Rational(3,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 1,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/16/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/17/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(3,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 2,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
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
                'a': 'A1pp',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 1,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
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
                'a': 'A1pp',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': (Rational(3,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 1,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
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
                'a': 'A2pp',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': (Rational(3,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/30/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/31/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/32/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/33/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': (Rational(3,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E9h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/37/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(3,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': (Rational(4,1) + Rational(-2,1)*exp(2*pi*I*Rational(2,5)) + Rational(-2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A1p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(4,1) + Rational(2,1)*exp(2*pi*I*Rational(2,5)) + Rational(2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A2p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/40/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E1pp',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E2p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E2pp',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E1p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 2,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 1,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(3,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E2pp',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E1p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/44/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/44/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': (Rational(6,1) + Rational(2,1)*exp(2*pi*I*Rational(2,5)) + Rational(2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A1p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {
                                        'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(-2,1)*exp(2*pi*I*Rational(2,5)) + Rational(-2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A2p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E2pp',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E1p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 2,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 1,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(3,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E1pp',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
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
                'a': 'E3h',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': (Rational(3,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E2p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 1,
                                        'k': 2
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/47/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/47/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E2pp',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/49/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/49/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/49/couplings/3',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/50/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/51/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': (Rational(6,1) + Rational(2,1)*exp(2*pi*I*Rational(2,5)) + Rational(2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A1p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(-2,1)*exp(2*pi*I*Rational(2,5)) + Rational(-2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A2p',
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
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D5h#/clebsch_gordan/products/52/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E2p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(3,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E1pp',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E9h',
                'couplings': [
                    {
                        'N': (Rational(4,1) + Rational(-2,1)*exp(2*pi*I*Rational(2,5)) + Rational(-2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A1p',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(4,1) + Rational(2,1)*exp(2*pi*I*Rational(2,5)) + Rational(2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A2p',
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
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E1pp',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 2,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 1,
                                        'k': 1
                                    }
                                ]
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
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(2,1),
                Rational(-2,1),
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
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                Rational(0,1)
            ]
        ],
        'classes': [
            ['E'],
            ['bE'],
            ['C5'],
            ['bC5'],
            ['C52'],
            ['bC52'],
            ['C2'],
            ['sh'],
            ['S5'],
            ['bS5'],
            ['S53'],
            ['bS53'],
            ['sv']
        ],
        'rows': [['E1h'], ['E3h'], ['E5h'], ['E7h'], ['E9h']]
    },
    'corepresentations': [
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,5)))],
                    [Rational(1,1), Rational(0,1)]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E1h'
        },
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,5)))],
                    [Rational(1,1), Rational(0,1)]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E3h'
        },
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [[Rational(0,1), Rational(1,1)], [Rational(1,1), Rational(0,1)]]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E5h'
        },
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [
                        Rational(0,1),
                        (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5)))
                    ],
                    [Rational(1,1), Rational(0,1)]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E7h'
        },
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,5)))],
                    [Rational(1,1), Rational(0,1)]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E9h'
        }
    ],
    'frame': 'magnetic/D10h-D5h#/frame',
    'fusion': {
        'corepresentations': ['A1p', 'A2p', 'E1p', 'E2p', 'A1pp', 'A2pp', 'E1pp', 'E2pp', 'E1h', 'E3h', 'E5h', 'E7h', 'E9h'],
        'products': [
            {'a': 'A1p', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A1p', 'b': 'E3h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {'a': 'A1p', 'b': 'E5h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {'a': 'A1p', 'b': 'E7h', 'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]},
            {'a': 'A1p', 'b': 'E9h', 'terms': [{'corepresentation': 'E9h', 'multiplicity': 1}]},
            {'a': 'A2p', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A2p', 'b': 'E3h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {'a': 'A2p', 'b': 'E5h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {'a': 'A2p', 'b': 'E7h', 'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]},
            {'a': 'A2p', 'b': 'E9h', 'terms': [{'corepresentation': 'E9h', 'multiplicity': 1}]},
            {
                'a': 'E1p',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E1h',
                'terms': [{'corepresentation': 'E9h', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E3h',
                'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E5h',
                'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E7h',
                'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E9h',
                'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E1h',
                'terms': [{'corepresentation': 'E9h', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E3h',
                'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E5h',
                'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E7h',
                'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E9h',
                'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]
            },
            {
                'a': 'E1pp',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'A1pp', 'multiplicity': 1},
                    {'corepresentation': 'A2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'A1pp', 'multiplicity': 1},
                    {'corepresentation': 'A2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'A1pp', 'multiplicity': 1},
                    {'corepresentation': 'A2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2D10h#',
        'H': 'double/2D5h#',
        'abstract_type': '(Z_20 x Z_2) : Z_2',
        'centralizer': {'normalizer_index': 20, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D10h-D5h#',
        'gap_smallgroup_id': [80, 38],
        'hermann_mauguin': "^d10'/mmm'",
        'magnetic_type': 'III',
        'node': 'n36',
        'normalizer': {'index': 2, 'symbol': "2D_10h1'"},
        'symbol': '2D_10h(D_5h)',
        'symmetry_number': 'rotation/D10h#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 20},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 22}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 44,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(1,1)},
                    {'exponents': [1, 2, 0], 'value': Rational(-1,1)},
                    {'exponents': [11, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2D5h#/invariants/binary',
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
                            'degree': 20
                        }
                    ],
                    'irrep': 'A2p',
                    'module': 'double/2D5h#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 10},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 12}
                    ],
                    'irrep': 'A1pp',
                    'module': 'double/2D5h#/invariants/binary/semi_invariants/1'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 10
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 12
                        }
                    ],
                    'irrep': 'A2pp',
                    'module': 'double/2D5h#/invariants/binary/semi_invariants/2'
                }
            ]
        },
        'molien': {'irreps': 'double/2D5h#/invariants/molien/irreps', 'levels': []},
        'two_vectors': 'magnetic/D10h-D5h#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D10h-D5h#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D10h-D5h.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E1h',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'B1u', 'multiplicity': 1},
                        {'irrep': 'E4u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 4, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 1]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 0, 0, 2, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 2, 0, 0, 0, 0, 1, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 2]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E3h',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'B1u', 'multiplicity': 1},
                        {'irrep': 'E2u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'electric-toroidal': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 1, 0, 1]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 1, 0, 1, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1, 0, 1, 0, 0, 1, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E5h',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'A1u', 'multiplicity': 1},
                        {'irrep': 'A2u', 'multiplicity': 1},
                        {'irrep': 'B1u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [1], 'electric-toroidal': [0, 2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 0, 1, 0, 1]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1, 0, 0, 0, 2, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 1, 2, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E7h',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'B1u', 'multiplicity': 1},
                        {'irrep': 'E2u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'electric-toroidal': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 1, 0, 1]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 1, 0, 1, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1, 0, 1, 0, 0, 1, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E9h',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'B1u', 'multiplicity': 1},
                        {'irrep': 'E4u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 4, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 1]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 0, 0, 2, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 2, 0, 0, 0, 0, 1, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 2]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'B1u', 'multiplicity': 1},
                        {'irrep': 'E4u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 4, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 1]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 0, 0, 2, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 2, 0, 0, 0, 0, 1, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 2]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 2},
                        {'irrep': 'E1g', 'multiplicity': 1},
                        {'irrep': 'E2g', 'multiplicity': 1},
                        {'irrep': 'B1u', 'multiplicity': 2},
                        {'irrep': 'E2u', 'multiplicity': 1},
                        {'irrep': 'E3u', 'multiplicity': 1},
                        {'irrep': 'E4u', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 6,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1, 2],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 0, 4, 2, 4]},
                    'electric-toroidal': {'count': [0, 1, 1, 2, 4]},
                    'magnetic': {'count': [0, 4, 0, 6, 2]},
                    'magnetic-toroidal': {'count': [0, 0, 3, 1, 4]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [2, 0, 2, 2, 0, 4, 0, 3, 1, 1, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 1, 1, 1, 3, 0, 4, 0, 2, 2, 0, 2]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 4, 0, 2, 2, 0, 3, 1, 1, 3]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 3, 1, 1, 3, 0, 2, 2, 0, 4]}
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': 'E1h',
            'terms': [
                {'irrep': 'A1g', 'multiplicity': 1},
                {'irrep': 'B1u', 'multiplicity': 1},
                {'irrep': 'E4u', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': 'E3h',
            'terms': [
                {'irrep': 'A1g', 'multiplicity': 1},
                {'irrep': 'B1u', 'multiplicity': 1},
                {'irrep': 'E2u', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': 'E5h',
            'terms': [
                {'irrep': 'A1g', 'multiplicity': 1},
                {'irrep': 'A1u', 'multiplicity': 1},
                {'irrep': 'A2u', 'multiplicity': 1},
                {'irrep': 'B1u', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': 'E7h',
            'terms': [
                {'irrep': 'A1g', 'multiplicity': 1},
                {'irrep': 'B1u', 'multiplicity': 1},
                {'irrep': 'E2u', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': 'E9h',
            'terms': [
                {'irrep': 'A1g', 'multiplicity': 1},
                {'irrep': 'B1u', 'multiplicity': 1},
                {'irrep': 'E4u', 'multiplicity': 1}
            ]
        }
    ],
    'monomorphism': {
        'map': [0, 1, 6, 7, 8, 9, 14, 15, 16, 17, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 42, 43, 48, 49, 50, 51, 56, 57, 58, 59, 71, 70, 72, 73, 74, 75, 76, 77, 78, 79]
    },
    'representative': 2,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C10', 'elements': [2, 4], 'sign': -1},
        {'class': 'bC10', 'elements': [3, 5], 'sign': -1},
        {'class': 'C5', 'elements': [6, 8], 'sign': 1},
        {'class': 'bC5', 'elements': [7, 9], 'sign': 1},
        {'class': 'C103', 'elements': [10, 12], 'sign': -1},
        {'class': 'bC103', 'elements': [11, 13], 'sign': -1},
        {'class': 'C52', 'elements': [14, 16], 'sign': 1},
        {'class': 'bC52', 'elements': [15, 17], 'sign': 1},
        {'class': 'C2', 'elements': [18, 19], 'sign': -1},
        {'class': 'C2p', 'elements': [20, 21, 22, 23, 24, 25, 26, 27, 28, 29], 'sign': -1},
        {'class': 'C2pp', 'elements': [30, 31, 32, 33, 34, 35, 36, 37, 38, 39], 'sign': 1},
        {'class': 'i', 'elements': [40], 'sign': -1},
        {'class': 'bi', 'elements': [41], 'sign': -1},
        {'class': 'sh', 'elements': [42, 43], 'sign': 1},
        {'class': 'S10', 'elements': [44, 46], 'sign': -1},
        {'class': 'bS10', 'elements': [45, 47], 'sign': -1},
        {'class': 'S5', 'elements': [48, 50], 'sign': 1},
        {'class': 'bS5', 'elements': [49, 51], 'sign': 1},
        {'class': 'S103', 'elements': [52, 54], 'sign': -1},
        {'class': 'bS103', 'elements': [53, 55], 'sign': -1},
        {'class': 'S53', 'elements': [56, 58], 'sign': 1},
        {'class': 'bS53', 'elements': [57, 59], 'sign': 1},
        {'class': 'sv', 'elements': [60, 61, 62, 63, 64, 65, 66, 67, 68, 69], 'sign': -1},
        {'class': 'sd', 'elements': [70, 71, 72, 73, 74, 75, 76, 77, 78, 79], 'sign': 1}
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2D10h#/spin_orbitals',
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
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 's', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'function': 's', 'twoMs': 1}],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A1g'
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
                                'corepresentation': 'E9h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_z', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                                'function': 'p_z',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A2u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E7h',
                                'dim': 2,
                                'from': {'irrep': 'E3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_x', 'twoMs': 1},
                                            {'e': Rational(-1,1), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'function': 'p_x', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E9h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_x', 'twoMs': -1},
                                            {'e': Rational(-1,1), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                                'function': 'p_x',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E1u'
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
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_z2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'function': 'd_z2', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A1g'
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
                                            {'e': Rational(1,1), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                                'function': 'd_yz',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E3h',
                                'dim': 2,
                                'from': {'irrep': 'E3hg', 'kappa': 1},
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
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,20))), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E1g'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E3h',
                                'dim': 2,
                                'from': {'irrep': 'E3hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_x2-y2', 'twoMs': 1},
                                            {'e': Rational(2,1), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(7,20))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E5h',
                                'dim': 2,
                                'from': {'irrep': 'E5hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            },
                                            {'e': Rational(2,1), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': 1},
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E2g'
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
                                'corepresentation': 'E9h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_z3', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                                'function': 'f_z3',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A2u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E7h',
                                'dim': 2,
                                'from': {'irrep': 'E3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': Rational(-1,1), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'function': 'f_xz2', 'twoMs': -1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                                                'function': 'f_yz2',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E9h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xz2', 'twoMs': -1},
                                            {'e': Rational(-1,1), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                                'function': 'f_xz2',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E1u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E5h',
                                'dim': 2,
                                'from': {'irrep': 'E5hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {'e': Rational(-2,1), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'f_z(x2-y2)', 'twoMs': -1},
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E7h',
                                'dim': 2,
                                'from': {'irrep': 'E3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {'e': Rational(-2,1), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(3,20))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E2u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E3h',
                                'dim': 2,
                                'from': {'irrep': 'E7hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {'e': Rational(-1,1), 'function': 'f_y(3x2-y2)', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E5h',
                                'dim': 2,
                                'from': {'irrep': 'E5hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {'e': Rational(-1,1), 'function': 'f_y(3x2-y2)', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'function': 'f_x(x2-3y2)', 'twoMs': 1},
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E3u'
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
                    'corepresentation': 'E1h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E1hg',
            'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E3h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E3hg',
            'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E5h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E5hg',
            'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E7h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E7hg',
            'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E9h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]},
                        {
                            'mu': 2,
                            'terms': [
                                {
                                    'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                    'i': 2
                                }
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'E9hg',
            'terms': [{'corepresentation': 'E9h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E9h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E1hu',
            'terms': [{'corepresentation': 'E9h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E7h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E3hu',
            'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E5h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E5hu',
            'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E3h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,20))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E7hu',
            'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {
                            'mu': 2,
                            'terms': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                                    'i': 1
                                }
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'E9hu',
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'twoM': 1}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'twoM': 3}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}],
                            'mu': 1
                        },
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 2}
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}],
                            'mu': 1
                        },
                        {'components': [{'e': Rational(-1,1), 'twoM': 5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'twoM': 7}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}],
                            'mu': 1
                        },
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E9h',
                    'dim': 2,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                    'twoM': 9
                                }
                            ],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}],
                            'mu': 1
                        },
                        {'components': [{'e': Rational(-1,1), 'twoM': 5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E9h',
                    'dim': 2,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                    'twoM': 9
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E9h',
                    'dim': 2,
                    'from': {'irrep': 'E9hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                    'twoM': -11
                                }
                            ],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}],
                            'mu': 1
                        },
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E9h',
                    'dim': 2,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                    'twoM': 9
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E9h',
                    'dim': 2,
                    'from': {'irrep': 'E9hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                    'twoM': -11
                                }
                            ],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}],
                            'mu': 1
                        },
                        {'components': [{'e': Rational(-1,1), 'twoM': 5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 15}],
                            'mu': 1
                        },
                        {'components': [{'e': Rational(-1,1), 'twoM': -15}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E9h',
                    'dim': 2,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                    'twoM': 9
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E9h',
                    'dim': 2,
                    'from': {'irrep': 'E9hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                    'twoM': -11
                                }
                            ],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 17}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'twoM': -17}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}],
                            'mu': 1
                        },
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 15}],
                            'mu': 1
                        },
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E9h',
                    'dim': 2,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                    'twoM': 9
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E9h',
                    'dim': 2,
                    'from': {'irrep': 'E9hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                    'twoM': -11
                                }
                            ],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'twoM': 1}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 19}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'twoM': -19}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 17}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'twoM': -17}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}],
                            'mu': 1
                        },
                        {'components': [{'e': Rational(-1,1), 'twoM': 5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 15}],
                            'mu': 1
                        },
                        {'components': [{'e': Rational(-1,1), 'twoM': -15}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E9h',
                    'dim': 2,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                    'twoM': 9
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E9h',
                    'dim': 2,
                    'from': {'irrep': 'E9hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                    'twoM': -11
                                }
                            ],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'twoM': 1}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 19}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'twoM': -19}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -21}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'twoM': 21}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 17}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'twoM': -17}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}],
                            'mu': 1
                        },
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 15}],
                            'mu': 1
                        },
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E9h',
                    'dim': 2,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                    'twoM': 9
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E9h',
                    'dim': 2,
                    'from': {'irrep': 'E9hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                    'twoM': -11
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
        'from': 'double/2D10h#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            {'E1h': 1, 'E3h': 0, 'E5h': 0, 'E7h': 0, 'E9h': 0},
            {'E1h': 1, 'E3h': 1, 'E5h': 0, 'E7h': 0, 'E9h': 0},
            {'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 0, 'E9h': 0},
            {'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 0},
            {'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
            {'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 2},
            {'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 2, 'E9h': 2}
        ],
        'twoJ_max': 13,
        'u': [
            {'E1h': 0, 'E3h': 0, 'E5h': 0, 'E7h': 0, 'E9h': 1},
            {'E1h': 0, 'E3h': 0, 'E5h': 0, 'E7h': 1, 'E9h': 1},
            {'E1h': 0, 'E3h': 0, 'E5h': 1, 'E7h': 1, 'E9h': 1},
            {'E1h': 0, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
            {'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
            {'E1h': 2, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
            {'E1h': 2, 'E3h': 2, 'E5h': 1, 'E7h': 1, 'E9h': 1}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D10h-D5h#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n39',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n39',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n39',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n39',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n33',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n33',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n16',
                'class_size': 10,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n16',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n18',
                'class_size': 10,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n18',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n33',
                'class_size': 1,
                'covers': ['n01', 'n02'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n39',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n16',
                'class_size': 5,
                'covers': ['n01', 'n03'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n24',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n18',
                'class_size': 5,
                'covers': ['n01'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n24',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n39',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n39',
                'order': 4,
                'record': 'magnetic-double/2S2-C1#',
                'symbol': '2S_2(C_1)'
            },
            {
                'centralizer': 'n33',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n39',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n18',
                'class_size': 5,
                'covers': ['n01', 'n04'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n24',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n16',
                'class_size': 5,
                'covers': ['n01'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n24',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n33',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n12',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n15',
                'normal': True,
                'normalizer': 'n39',
                'order': 5,
                'record': 'double/C5#',
                'symbol': 'C_5'
            },
            {
                'centralizer': 'n08',
                'class_size': 5,
                'covers': ['n05', 'n06', 'n07'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n24',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n33',
                'class_size': 1,
                'covers': ['n05', 'n08', 'n09'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n39',
                'order': 8,
                'record': 'magnetic-double/2C2h-C1v#',
                'symbol': '2C_2h(C_1v)'
            },
            {
                'centralizer': 'n08',
                'class_size': 5,
                'covers': ['n05', 'n10', 'n11'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n24',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n16',
                'class_size': 5,
                'covers': ['n06', 'n08', 'n11'],
                'id': 'n16',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n24',
                'order': 8,
                'record': 'magnetic-double/2C2h-C1v#',
                'symbol': '2C_2h(C_1v)'
            },
            {
                'centralizer': 'n08',
                'class_size': 5,
                'covers': ['n06', 'n09', 'n10'],
                'id': 'n17',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n12',
                'normal': False,
                'normalizer': 'n24',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n18',
                'class_size': 5,
                'covers': ['n07', 'n08', 'n10'],
                'id': 'n18',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n24',
                'order': 8,
                'record': 'magnetic-double/2C2h-C2#',
                'symbol': '2C_2h(C_2)'
            },
            {
                'centralizer': 'n08',
                'class_size': 5,
                'covers': ['n07', 'n09', 'n11'],
                'id': 'n19',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n24',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n33',
                'class_size': 1,
                'covers': ['n01', 'n12'],
                'id': 'n20',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n15',
                'normal': True,
                'normalizer': 'n39',
                'order': 10,
                'record': 'double/2C5#',
                'symbol': '2C_5'
            },
            {
                'centralizer': 'n33',
                'class_size': 2,
                'covers': ['n02', 'n12'],
                'id': 'n21',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n33',
                'order': 10,
                'record': 'magnetic-double/C10-C5#',
                'symbol': 'C_10(C_5)'
            },
            {
                'centralizer': 'n08',
                'class_size': 2,
                'covers': ['n03', 'n12'],
                'id': 'n22',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n35',
                'order': 10,
                'record': 'magnetic-double/D5-C5#',
                'symbol': 'D_5(C_5)'
            },
            {
                'centralizer': 'n08',
                'class_size': 2,
                'covers': ['n04', 'n12'],
                'id': 'n23',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n22',
                'normal': False,
                'normalizer': 'n37',
                'order': 10,
                'record': 'magnetic-double/C5v-C5#',
                'symbol': 'C_5v(C_5)'
            },
            {
                'centralizer': 'n08',
                'class_size': 5,
                'covers': ['n13', 'n14', 'n15', 'n16', 'n17', 'n18', 'n19'],
                'id': 'n24',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n24',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2v#',
                'symbol': '2D_2h(C_2v)'
            },
            {
                'centralizer': 'n33',
                'class_size': 1,
                'covers': ['n05', 'n20', 'n21'],
                'id': 'n25',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n17',
                'normal': True,
                'normalizer': 'n39',
                'order': 20,
                'record': 'magnetic-double/2C10-C5#',
                'symbol': '2C_10(C_5)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n06', 'n20', 'n22'],
                'id': 'n26',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': True,
                'normalizer': 'n39',
                'order': 20,
                'record': 'magnetic-double/2D5-C5#',
                'symbol': '2D_5(C_5)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n07', 'n20'],
                'id': 'n27',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n19',
                'normal': True,
                'normalizer': 'n39',
                'order': 20,
                'record': 'double/2D5#',
                'symbol': '2D_5'
            },
            {
                'centralizer': 'n33',
                'class_size': 1,
                'covers': ['n08', 'n20'],
                'id': 'n28',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n20',
                'normal': True,
                'normalizer': 'n39',
                'order': 20,
                'record': 'magnetic-double/2S10-C5#',
                'symbol': '2S_10(C_5)'
            },
            {
                'centralizer': 'n33',
                'class_size': 1,
                'covers': ['n09', 'n20'],
                'id': 'n29',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n21',
                'normal': True,
                'normalizer': 'n39',
                'order': 20,
                'record': 'double/2C5h#',
                'symbol': '2C_5h'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n10', 'n20', 'n23'],
                'id': 'n30',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n22',
                'normal': True,
                'normalizer': 'n39',
                'order': 20,
                'record': 'magnetic-double/2C5v-C5#',
                'symbol': '2C_5v(C_5)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n11', 'n20'],
                'id': 'n31',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n23',
                'normal': True,
                'normalizer': 'n39',
                'order': 20,
                'record': 'double/2C5v#',
                'symbol': '2C_5v'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n13', 'n25', 'n26', 'n27'],
                'id': 'n32',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n39',
                'order': 40,
                'record': 'magnetic-double/2D10-D5#',
                'symbol': '2D_10(D_5)'
            },
            {
                'centralizer': 'n33',
                'class_size': 1,
                'covers': ['n14', 'n25', 'n28', 'n29'],
                'id': 'n33',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n25',
                'normal': True,
                'normalizer': 'n39',
                'order': 40,
                'record': 'magnetic-double/2C10h-C5h#',
                'symbol': '2C_10h(C_5h)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n15', 'n25', 'n30', 'n31'],
                'id': 'n34',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n26',
                'normal': True,
                'normalizer': 'n39',
                'order': 40,
                'record': 'magnetic-double/2C10v-C5v#',
                'symbol': '2C_10v(C_5v)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n16', 'n26', 'n28', 'n31'],
                'id': 'n35',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': True,
                'normalizer': 'n39',
                'order': 40,
                'record': 'magnetic-double/2D5d-C5v#',
                'symbol': '2D_5d(C_5v)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n17', 'n26', 'n29', 'n30'],
                'id': 'n36',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': True,
                'normalizer': 'n39',
                'order': 40,
                'record': 'magnetic-double/2D5h-C5h#',
                'symbol': '2D_5h(C_5h)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n18', 'n27', 'n28', 'n30'],
                'id': 'n37',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n29',
                'normal': True,
                'normalizer': 'n39',
                'order': 40,
                'record': 'magnetic-double/2D5d-D5#',
                'symbol': '2D_5d(D_5)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n19', 'n27', 'n29', 'n31'],
                'id': 'n38',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n39',
                'order': 40,
                'record': 'double/2D5h#',
                'symbol': '2D_5h'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n24', 'n32', 'n33', 'n34', 'n35', 'n36', 'n37', 'n38'],
                'id': 'n39',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n39',
                'order': 80,
                'record': 'magnetic-double/2D10h-D5h#',
                'symbol': '2D_10h(D_5h)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'corepresentation': 'E1h',
            'symmetrized_cube': [
                {'corepresentation': 'E1h', 'multiplicity': 1},
                {'corepresentation': 'E3h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2p', 'multiplicity': 1},
                {'corepresentation': 'E1pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'corepresentation': 'E3h',
            'symmetrized_cube': [
                {'corepresentation': 'E3h', 'multiplicity': 1},
                {'corepresentation': 'E9h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2p', 'multiplicity': 1},
                {'corepresentation': 'E2pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'corepresentation': 'E5h',
            'symmetrized_cube': [{'corepresentation': 'E5h', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A2p', 'multiplicity': 1},
                {'corepresentation': 'A1pp', 'multiplicity': 1},
                {'corepresentation': 'A2pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'corepresentation': 'E7h',
            'symmetrized_cube': [
                {'corepresentation': 'E1h', 'multiplicity': 1},
                {'corepresentation': 'E7h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2p', 'multiplicity': 1},
                {'corepresentation': 'E2pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'corepresentation': 'E9h',
            'symmetrized_cube': [
                {'corepresentation': 'E7h', 'multiplicity': 1},
                {'corepresentation': 'E9h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2p', 'multiplicity': 1},
                {'corepresentation': 'E1pp', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2D5h#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D10h-D5h#/corepresentations',
    'vector_products': 'magnetic/D10h-D5h#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 7, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 1, '2,1': 7, '2,2': 6, '3,1': 1},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1h',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 2, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 5], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 2, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 4, '2,1': 4, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 4, '2,1': 4, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E3h',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 1, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 1, 0, 1, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 5], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 4, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 3, '2,2': 6, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 4, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E5h',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 5], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 2, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 4, '2,1': 4, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 4, '2,1': 4, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E7h',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 1, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 1, 0, 1, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 5], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 7, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 1, '2,1': 7, '2,2': 6, '3,1': 1},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E9h',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 2, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 5], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 7, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 1, '2,1': 7, '2,2': 6, '3,1': 1},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 2, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 5], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 17, '1,3': 3, '2,1': 3, '2,2': 23, '3,1': 3},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 17, '1,3': 17, '2,1': 17, '2,2': 23, '3,1': 17},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 8, '2,1': 17, '2,2': 23, '3,1': 8},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 3, '1,3': 20, '2,1': 1, '2,2': 23, '3,1': 20},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [2, 1, 2, 1, 0, 0, 0, 0, 1, 2, 1, 2]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [2, 4, 2, 2, 0, 0, 0, 1, 1, 3, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [2, 0, 2, 2, 0, 4, 0, 3, 1, 1, 1]},
                'polar_odd': {'denominator': [2, 2, 5], 'numerator': [2, 0, 2, 1, 0, 1]}
            }
        }
    ]
}
