# 2S16-C8 (2S_16(C_8)): data/json/2S16-C8.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': False,
            'class': 'S16',
            'element_order': 32,
            'inverse_class': 'bS1615',
            'power_map': 'C8'
        },
        {
            'ambivalent': False,
            'class': 'bS16',
            'element_order': 32,
            'inverse_class': 'S1615',
            'power_map': 'C8'
        },
        {
            'ambivalent': False,
            'class': 'S163',
            'element_order': 32,
            'inverse_class': 'bS1613',
            'power_map': 'C83'
        },
        {
            'ambivalent': False,
            'class': 'bS163',
            'element_order': 32,
            'inverse_class': 'S1613',
            'power_map': 'C83'
        },
        {
            'ambivalent': False,
            'class': 'S165',
            'element_order': 32,
            'inverse_class': 'bS1611',
            'power_map': 'bC85'
        },
        {
            'ambivalent': False,
            'class': 'bS165',
            'element_order': 32,
            'inverse_class': 'S1611',
            'power_map': 'bC85'
        },
        {
            'ambivalent': False,
            'class': 'S167',
            'element_order': 32,
            'inverse_class': 'bS169',
            'power_map': 'bC87'
        },
        {
            'ambivalent': False,
            'class': 'bS167',
            'element_order': 32,
            'inverse_class': 'S169',
            'power_map': 'bC87'
        },
        {
            'ambivalent': False,
            'class': 'S169',
            'element_order': 32,
            'inverse_class': 'bS167',
            'power_map': 'bC8'
        },
        {
            'ambivalent': False,
            'class': 'bS169',
            'element_order': 32,
            'inverse_class': 'S167',
            'power_map': 'bC8'
        },
        {
            'ambivalent': False,
            'class': 'S1611',
            'element_order': 32,
            'inverse_class': 'bS165',
            'power_map': 'bC83'
        },
        {
            'ambivalent': False,
            'class': 'bS1611',
            'element_order': 32,
            'inverse_class': 'S165',
            'power_map': 'bC83'
        },
        {
            'ambivalent': False,
            'class': 'S1613',
            'element_order': 32,
            'inverse_class': 'bS163',
            'power_map': 'C85'
        },
        {
            'ambivalent': False,
            'class': 'bS1613',
            'element_order': 32,
            'inverse_class': 'S163',
            'power_map': 'C85'
        },
        {
            'ambivalent': False,
            'class': 'S1615',
            'element_order': 32,
            'inverse_class': 'bS16',
            'power_map': 'C87'
        },
        {
            'ambivalent': False,
            'class': 'bS1615',
            'element_order': 32,
            'inverse_class': 'S16',
            'power_map': 'C87'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A', 'B', '1E1', '1E2', '1E3', '1E1h', '1E3h', '1E5h', '1E7h'],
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
                        'pointer': 'double/2C8#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'double/2C8#/clebsch_gordan/products/2/couplings/0',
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
                        'pointer': 'double/2C8#/clebsch_gordan/products/4/couplings/0',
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
                        'pointer': 'double/2C8#/clebsch_gordan/products/6/couplings/0',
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
                        'c': '1E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E7h',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 1, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E3h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E5h',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'i': 1, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E5h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3h',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'i': 1, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1h',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'i': 1, 'k': 1}]
                            }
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
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8#/clebsch_gordan/products/16/couplings/0',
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
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8#/clebsch_gordan/products/18/couplings/0',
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
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8#/clebsch_gordan/products/20/couplings/0',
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
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'i': 1, 'k': 1}]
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
                        'N': Rational(1,1),
                        'c': '1E3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8#/clebsch_gordan/products/32/couplings/0',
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
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8#/clebsch_gordan/products/34/couplings/0',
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
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'i': 1, 'k': 1}]
                            }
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
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'i': 1, 'k': 1}]
                            }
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
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8#/clebsch_gordan/products/48/couplings/0',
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
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E7h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'i': 1, 'k': 1}]
                            }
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
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E5h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'i': 1, 'k': 1}]
                            }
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
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1, 'k': 2}]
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
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 1, 'k': 1}]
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
                        'N': (Rational(4,1) + Rational(2,1)*exp(2*pi*I*Rational(1,16)) + Rational(-2,1)*exp(2*pi*I*Rational(7,16))),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': (Rational(4,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,16)) + Rational(2,1)*exp(2*pi*I*Rational(7,16))),
                        'c': 'A',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8#/clebsch_gordan/products/64/couplings/0',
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
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8#/clebsch_gordan/products/66/couplings/0',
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
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8#/clebsch_gordan/products/70/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 1, 'k': 2}]
                            }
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
                        'N': (Rational(4,1) + Rational(2,1)*exp(2*pi*I*Rational(3,16)) + Rational(-2,1)*exp(2*pi*I*Rational(5,16))),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': (Rational(4,1) + Rational(-2,1)*exp(2*pi*I*Rational(3,16)) + Rational(2,1)*exp(2*pi*I*Rational(5,16))),
                        'c': 'A',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8#/clebsch_gordan/products/79/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8#/clebsch_gordan/products/81/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'i': 1, 'k': 2}]
                            }
                        ],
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
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1, 'k': 1}]
                            }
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
                        'N': (Rational(4,1) + Rational(-2,1)*exp(2*pi*I*Rational(3,16)) + Rational(2,1)*exp(2*pi*I*Rational(5,16))),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': (Rational(4,1) + Rational(2,1)*exp(2*pi*I*Rational(3,16)) + Rational(-2,1)*exp(2*pi*I*Rational(5,16))),
                        'c': 'A',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2, 'k': 1}
                                ]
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
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1, 'k': 1}]
                            }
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
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}]
                            }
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
                        'N': (Rational(4,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,16)) + Rational(2,1)*exp(2*pi*I*Rational(7,16))),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': (Rational(4,1) + Rational(2,1)*exp(2*pi*I*Rational(1,16)) + Rational(-2,1)*exp(2*pi*I*Rational(7,16))),
                        'c': 'A',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2, 'k': 1}
                                ]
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
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1, 'k': 1}]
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                Rational(0,1)
            ]
        ],
        'classes': [
            ['E'],
            ['bE'],
            ['C8', 'C87'],
            ['bC8', 'bC87'],
            ['C4', 'C43'],
            ['bC4', 'bC43'],
            ['C83', 'C85'],
            ['bC83', 'bC85'],
            ['C2', 'bC2']
        ],
        'rows': [['1E1h', '2E1h'], ['1E3h', '2E3h'], ['1E5h', '2E5h'], ['1E7h', '2E7h']]
    },
    'corepresentations': [
        {'case': 'c', 'indicator': 0, 'irrep': '1E1h', 'partner': '2E1h'},
        {'case': 'c', 'indicator': 0, 'irrep': '1E3h', 'partner': '2E3h'},
        {'case': 'c', 'indicator': 0, 'irrep': '1E5h', 'partner': '2E5h'},
        {'case': 'c', 'indicator': 0, 'irrep': '1E7h', 'partner': '2E7h'}
    ],
    'frame': 'magnetic/S16-C8#/frame',
    'fusion': {
        'corepresentations': ['A', 'B', '1E1', '1E2', '1E3', '1E1h', '1E3h', '1E5h', '1E7h'],
        'products': [
            {'a': 'A', 'b': '1E1h', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E3h', 'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E5h', 'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E7h', 'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E1h', 'terms': [{'corepresentation': '1E7h', 'multiplicity': 2}]},
            {'a': 'B', 'b': '1E3h', 'terms': [{'corepresentation': '1E5h', 'multiplicity': 2}]},
            {'a': 'B', 'b': '1E5h', 'terms': [{'corepresentation': '1E3h', 'multiplicity': 2}]},
            {'a': 'B', 'b': '1E7h', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 2}]},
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
                    {'corepresentation': '1E7h', 'multiplicity': 1}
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
                    {'corepresentation': '1E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': '1E3h', 'multiplicity': 1},
                    {'corepresentation': '1E5h', 'multiplicity': 1}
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
                    {'corepresentation': '1E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3',
                'b': '1E5h',
                'terms': [
                    {'corepresentation': '1E1h', 'multiplicity': 1},
                    {'corepresentation': '1E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3',
                'b': '1E7h',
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
                    {'corepresentation': 'B', 'multiplicity': 1},
                    {'corepresentation': '1E3', 'multiplicity': 1}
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
                    {'corepresentation': 'B', 'multiplicity': 1},
                    {'corepresentation': '1E1', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3h',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': '1E2', 'multiplicity': 1},
                    {'corepresentation': '1E3', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5h',
                'b': '1E5h',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E3', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5h',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': '1E1', 'multiplicity': 1},
                    {'corepresentation': '1E2', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E7h',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E1', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2S16#',
        'H': 'double/2C8#',
        'abstract_type': 'double/2S16#/group/abstract_type',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/S16-C8#',
        'gap_smallgroup_id': 'double/2S16#/group/gap_smallgroup_id',
        'hermann_mauguin': "^d-16'",
        'magnetic_type': 'III',
        'node': 'n04',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2D_infh1'"},
        'symbol': '2S_16(C_8)',
        'symmetry_number': 'rotation/S16#/group/symmetry_number'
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
                    'degree': 16
                },
                {
                    'components': [{'generator': 2, 'q': [1, 1]}, {'generator': 3, 'q': [1, 1]}],
                    'degree': 16,
                    'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                }
            ],
            'real_form': 'pointless',
            'relation': {
                'degree': 32,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(1,1)},
                    {'exponents': [0, 2, 0], 'value': Rational(1,1)},
                    {'exponents': [16, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2C8#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'b',
                    'irrep': 'B',
                    'module': 'double/2C8#/invariants/binary/semi_invariants/0',
                    'pairs': [{'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 8}]
                },
                {
                    'case': 'c',
                    'irrep': '1E1',
                    'module': 'double/2C8#/invariants/binary/semi_invariants/1',
                    'partner': '2E1'
                },
                {
                    'case': 'c',
                    'irrep': '2E1',
                    'module': 'double/2C8#/invariants/binary/semi_invariants/2',
                    'partner': '1E1'
                },
                {
                    'case': 'c',
                    'irrep': '1E2',
                    'module': 'double/2C8#/invariants/binary/semi_invariants/3',
                    'partner': '2E2'
                },
                {
                    'case': 'c',
                    'irrep': '2E2',
                    'module': 'double/2C8#/invariants/binary/semi_invariants/4',
                    'partner': '1E2'
                },
                {
                    'case': 'c',
                    'irrep': '1E3',
                    'module': 'double/2C8#/invariants/binary/semi_invariants/5',
                    'partner': '2E3'
                },
                {
                    'case': 'c',
                    'irrep': '2E3',
                    'module': 'double/2C8#/invariants/binary/semi_invariants/6',
                    'partner': '1E3'
                },
                {
                    'case': 'c',
                    'irrep': '1E1h',
                    'module': 'double/2C8#/invariants/binary/semi_invariants/7',
                    'partner': '2E1h'
                },
                {
                    'case': 'c',
                    'irrep': '2E1h',
                    'module': 'double/2C8#/invariants/binary/semi_invariants/8',
                    'partner': '1E1h'
                },
                {
                    'case': 'c',
                    'irrep': '1E3h',
                    'module': 'double/2C8#/invariants/binary/semi_invariants/9',
                    'partner': '2E3h'
                },
                {
                    'case': 'c',
                    'irrep': '2E3h',
                    'module': 'double/2C8#/invariants/binary/semi_invariants/10',
                    'partner': '1E3h'
                },
                {
                    'case': 'c',
                    'irrep': '1E5h',
                    'module': 'double/2C8#/invariants/binary/semi_invariants/11',
                    'partner': '2E5h'
                },
                {
                    'case': 'c',
                    'irrep': '2E5h',
                    'module': 'double/2C8#/invariants/binary/semi_invariants/12',
                    'partner': '1E5h'
                },
                {
                    'case': 'c',
                    'irrep': '1E7h',
                    'module': 'double/2C8#/invariants/binary/semi_invariants/13',
                    'partner': '2E7h'
                },
                {
                    'case': 'c',
                    'irrep': '2E7h',
                    'module': 'double/2C8#/invariants/binary/semi_invariants/14',
                    'partner': '1E7h'
                }
            ]
        },
        'molien': {
            'irreps': 'double/2C8#/invariants/molien/irreps',
            'levels': [
                {
                    'case': 'c',
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'hilbert_series': 'double/2C8#/invariants/molien/levels/0/hilbert_series',
                    'members': ['1E1h', '2E1h']
                },
                {
                    'case': 'c',
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'hilbert_series': 'double/2C8#/invariants/molien/levels/1/hilbert_series',
                    'members': ['1E3h', '2E3h']
                },
                {
                    'case': 'c',
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'hilbert_series': 'double/2C8#/invariants/molien/levels/2/hilbert_series',
                    'members': ['1E5h', '2E5h']
                },
                {
                    'case': 'c',
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'hilbert_series': 'double/2C8#/invariants/molien/levels/3/hilbert_series',
                    'members': ['1E7h', '2E7h']
                }
            ]
        },
        'two_vectors': 'magnetic/S16-C8#/invariants/two_vectors',
        'vector_pairs': 'magnetic/S16-C8#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2S16-C8.json.gz',
        'levels': [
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
                        {'irrep': '1E1', 'multiplicity': 1}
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
                        'denominator': [2, 16],
                        'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 2, 1, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [1, 1, 2, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 3, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 16],
                        'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 2, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [1, 1, 2, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 3, 1]
                    }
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
                        {'irrep': '1E3', 'multiplicity': 1}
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
                        'denominator': [2, 16],
                        'numerator': [1, 1, 0, 2, 0, 0, 2, 0, 2, 2, 0, 0, 2, 2, 0, 0, 1, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [1, 1, 0, 0, 2, 2, 0, 0, 2, 2, 0, 2, 0, 0, 2, 0, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 16],
                        'numerator': [1, 1, 0, 2, 0, 0, 2, 0, 2, 2, 0, 0, 2, 2, 0, 0, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [1, 1, 0, 0, 2, 2, 0, 0, 2, 2, 0, 2, 0, 0, 2, 0, 1, 1]
                    }
                }
            },
            {
                'blocks': ['1E5h', '2E5h'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1E5h',
                'operators': {
                    'terms': [
                        {'irrep': 'A', 'multiplicity': 1},
                        {'irrep': 'B', 'multiplicity': 1},
                        {'irrep': '1E5', 'multiplicity': 1}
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
                    'electric': {'count': [1, 1, 1, 1, 3]},
                    'electric-toroidal': {'count': [1, 1, 1, 3, 1]},
                    'magnetic': {'count': [1, 1, 1, 1, 3]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 3, 1]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 16],
                        'numerator': [1, 1, 0, 0, 2, 2, 0, 0, 2, 2, 0, 2, 0, 0, 2, 0, 1, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [1, 1, 0, 2, 0, 0, 2, 0, 2, 2, 0, 0, 2, 2, 0, 0, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 16],
                        'numerator': [1, 1, 0, 0, 2, 2, 0, 0, 2, 2, 0, 2, 0, 0, 2, 0, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [1, 1, 0, 2, 0, 0, 2, 0, 2, 2, 0, 0, 2, 2, 0, 0, 1, 1]
                    }
                }
            },
            {
                'blocks': ['1E7h', '2E7h'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1E7h',
                'operators': {
                    'terms': [
                        {'irrep': 'A', 'multiplicity': 1},
                        {'irrep': 'B', 'multiplicity': 1},
                        {'irrep': '1E7', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {
                        'electric': [1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 3, 1, 3]},
                    'electric-toroidal': {'count': [1, 3, 1, 3, 1]},
                    'magnetic': {'count': [1, 1, 3, 1, 3]},
                    'magnetic-toroidal': {'count': [1, 3, 1, 3, 1]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 16],
                        'numerator': [1, 1, 2, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 3, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 2, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 16],
                        'numerator': [1, 1, 2, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 3, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 2, 1, 1]
                    }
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
                        {'irrep': '1E1', 'multiplicity': 1}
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
                        'denominator': [2, 16],
                        'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 2, 1, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [1, 1, 2, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 3, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 16],
                        'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 2, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [1, 1, 2, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 3, 1]
                    }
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
                        {'irrep': '1E1', 'multiplicity': 2},
                        {'irrep': '1E2', 'multiplicity': 1},
                        {'irrep': '1E3', 'multiplicity': 1},
                        {'irrep': '1E6', 'multiplicity': 1},
                        {'irrep': '1E7', 'multiplicity': 1}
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
                        'denominator': [2, 16],
                        'numerator': [2, 6, 4, 4, 0, 0, 4, 4, 8, 6, 6, 2, 2, 2, 2, 6, 4, 2]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [2, 4, 6, 2, 2, 2, 2, 6, 6, 8, 4, 4, 0, 0, 4, 4, 6, 2]
                    },
                    'magnetic': {
                        'denominator': [2, 16],
                        'numerator': [2, 6, 4, 4, 0, 0, 4, 4, 8, 6, 6, 2, 2, 2, 2, 6, 4, 2]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [2, 4, 6, 2, 2, 2, 2, 6, 6, 8, 4, 4, 0, 0, 4, 4, 6, 2]
                    }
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
                {'irrep': '1E1', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': '1E3h',
            'terms': [
                {'irrep': 'A', 'multiplicity': 1},
                {'irrep': 'B', 'multiplicity': 1},
                {'irrep': '1E3', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': '1E5h',
            'terms': [
                {'irrep': 'A', 'multiplicity': 1},
                {'irrep': 'B', 'multiplicity': 1},
                {'irrep': '1E5', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': '1E7h',
            'terms': [
                {'irrep': 'A', 'multiplicity': 1},
                {'irrep': 'B', 'multiplicity': 1},
                {'irrep': '1E7', 'multiplicity': 1}
            ]
        }
    ],
    'monomorphism': {'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]},
    'representative': 16,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C8', 'elements': [2], 'sign': 1},
        {'class': 'bC8', 'elements': [3], 'sign': 1},
        {'class': 'C4', 'elements': [4], 'sign': 1},
        {'class': 'bC4', 'elements': [5], 'sign': 1},
        {'class': 'C83', 'elements': [6], 'sign': 1},
        {'class': 'bC83', 'elements': [7], 'sign': 1},
        {'class': 'C2', 'elements': [8], 'sign': 1},
        {'class': 'bC2', 'elements': [9], 'sign': 1},
        {'class': 'C85', 'elements': [10], 'sign': 1},
        {'class': 'bC85', 'elements': [11], 'sign': 1},
        {'class': 'C43', 'elements': [12], 'sign': 1},
        {'class': 'bC43', 'elements': [13], 'sign': 1},
        {'class': 'C87', 'elements': [14], 'sign': 1},
        {'class': 'bC87', 'elements': [15], 'sign': 1},
        {'class': 'S16', 'elements': [16], 'sign': -1},
        {'class': 'bS16', 'elements': [17], 'sign': -1},
        {'class': 'S163', 'elements': [18], 'sign': -1},
        {'class': 'bS163', 'elements': [19], 'sign': -1},
        {'class': 'S165', 'elements': [20], 'sign': -1},
        {'class': 'bS165', 'elements': [21], 'sign': -1},
        {'class': 'S167', 'elements': [22], 'sign': -1},
        {'class': 'bS167', 'elements': [23], 'sign': -1},
        {'class': 'S169', 'elements': [24], 'sign': -1},
        {'class': 'bS169', 'elements': [25], 'sign': -1},
        {'class': 'S1611', 'elements': [26], 'sign': -1},
        {'class': 'bS1611', 'elements': [27], 'sign': -1},
        {'class': 'S1613', 'elements': [28], 'sign': -1},
        {'class': 'bS1613', 'elements': [29], 'sign': -1},
        {'class': 'S1615', 'elements': [30], 'sign': -1},
        {'class': 'bS1615', 'elements': [31], 'sign': -1}
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2S16#/spin_orbitals',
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
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(9,32))), 'function': 's', 'twoMs': -1}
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
                                'from': {'irrep': '1E15h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'p_z', 'twoMs': 1}], 'mu': 1},
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(9,32))), 'function': 'p_z', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E15h', 'kappa': 1},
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
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(9,32))), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,32))), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E3h',
                                'dim': 2,
                                'from': {'irrep': '1E13h', 'kappa': 1},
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
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,32))), 'function': 'p_x', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,32))), 'function': 'p_y', 'twoMs': -1}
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
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(9,32))), 'function': 'd_z2', 'twoMs': -1}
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
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,32))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(3,32))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E5h',
                                'dim': 2,
                                'from': {'irrep': '1E5h', 'kappa': 1},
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
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(13,32))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(5,32))), 'function': 'd_xy', 'twoMs': -1}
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
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(9,32))), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,32))), 'function': 'd_zx', 'twoMs': 1}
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
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(11,32))), 'function': 'd_yz', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,32))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': '1E7',
                        'partner': '2E7'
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
                                'from': {'irrep': '1E15h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'function': 'f_z3', 'twoMs': 1}], 'mu': 1},
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(9,32))), 'function': 'f_z3', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 2,
                                'from': {'irrep': '1E15h', 'kappa': 1},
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
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(9,32))), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,32))), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E3h',
                                'dim': 2,
                                'from': {'irrep': '1E13h', 'kappa': 1},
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
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,32))),
                                                'function': 'f_xz2',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,32))),
                                                'function': 'f_yz2',
                                                'twoMs': -1
                                            }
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
                                'corepresentation': '1E5h',
                                'dim': 2,
                                'from': {'irrep': '1E11h', 'kappa': 1},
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
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(13,32))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,32))),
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
                                'from': {'irrep': '1E9h', 'kappa': 1},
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
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(15,32))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,32))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': '1E3',
                        'partner': '2E3'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E3h',
                                'dim': 2,
                                'from': {'irrep': '1E13h', 'kappa': 1},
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
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(11,32))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(3,32))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E5h',
                                'dim': 2,
                                'from': {'irrep': '1E11h', 'kappa': 1},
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
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(13,32))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(5,32))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': '1E6',
                        'partner': '2E6'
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
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(9,32))), 'i': 2}]}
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
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(11,32))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E3h',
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
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(13,32))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E5h',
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
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(15,32))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E7h',
            'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E7h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(15,32))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E9h',
            'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E5h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(13,32))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E11h',
            'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E3h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,32))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E13h',
            'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(9,32))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E15h',
            'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 66,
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(9,32))), 'twoM': -1}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(9,32))), 'twoM': -1}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(11,32))), 'twoM': -3}],
                            'mu': 2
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(9,32))), 'twoM': -1}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,32))), 'twoM': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(13,32))), 'twoM': -5}],
                            'mu': 2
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(9,32))), 'twoM': -1}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(11,32))), 'twoM': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(13,32))), 'twoM': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(15,32))), 'twoM': -7}],
                            'mu': 2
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(9,32))), 'twoM': -1}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,32))), 'twoM': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(13,32))), 'twoM': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(15,32))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(15,32))), 'twoM': 9}],
                            'mu': 2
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(9,32))), 'twoM': -1}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(11,32))), 'twoM': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(13,32))), 'twoM': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E11h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(13,32))), 'twoM': 11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(15,32))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(15,32))), 'twoM': 9}],
                            'mu': 2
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(9,32))), 'twoM': -1}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,32))), 'twoM': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E13h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(11,32))), 'twoM': 13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(13,32))), 'twoM': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E11h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(13,32))), 'twoM': 11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(15,32))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(15,32))), 'twoM': 9}],
                            'mu': 2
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(9,32))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E15h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(9,32))), 'twoM': 15}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(11,32))), 'twoM': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E13h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,32))), 'twoM': 13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(13,32))), 'twoM': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E11h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(13,32))), 'twoM': 11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(15,32))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(15,32))), 'twoM': 9}],
                            'mu': 2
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(9,32))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E15h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(9,32))), 'twoM': 15}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E15h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(9,32))), 'twoM': -17}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,32))), 'twoM': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E13h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(11,32))), 'twoM': 13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(13,32))), 'twoM': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E11h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(13,32))), 'twoM': 11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(15,32))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(15,32))), 'twoM': 9}],
                            'mu': 2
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(9,32))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E15h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(9,32))), 'twoM': 15}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E15h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(9,32))), 'twoM': -17}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(11,32))), 'twoM': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E13h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,32))), 'twoM': 13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E13h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 19}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,32))), 'twoM': -19}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(13,32))), 'twoM': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E11h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(13,32))), 'twoM': 11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(15,32))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(15,32))), 'twoM': 9}],
                            'mu': 2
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(9,32))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E15h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(9,32))), 'twoM': 15}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 2,
                    'from': {'irrep': '1E15h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(9,32))), 'twoM': -17}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,32))), 'twoM': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E13h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(11,32))), 'twoM': 13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 2,
                    'from': {'irrep': '1E13h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 19}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(11,32))), 'twoM': -19}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(13,32))), 'twoM': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E11h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(13,32))), 'twoM': 11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 2,
                    'from': {'irrep': '1E11h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 21}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(13,32))), 'twoM': -21}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(15,32))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(15,32))), 'twoM': 9}],
                            'mu': 2
                        }
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2S16#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            {'1E1h': 1, '1E3h': 0, '1E5h': 0, '1E7h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 0, '1E7h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 2},
            {'1E1h': 1, '1E3h': 1, '1E5h': 2, '1E7h': 2},
            {'1E1h': 1, '1E3h': 2, '1E5h': 2, '1E7h': 2}
        ],
        'twoJ_max': 13,
        'u': [
            {'1E1h': 1, '1E3h': 0, '1E5h': 0, '1E7h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 0, '1E7h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 0},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 1},
            {'1E1h': 1, '1E3h': 1, '1E5h': 1, '1E7h': 2},
            {'1E1h': 1, '1E3h': 1, '1E5h': 2, '1E7h': 2},
            {'1E1h': 1, '1E3h': 2, '1E5h': 2, '1E7h': 2}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/S16-C8#/subgroup_lattice',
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
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n05',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n02'],
                'id': 'n03',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n05',
                'order': 8,
                'record': 'double/2C4#',
                'symbol': '2C_4'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n03'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n05',
                'order': 16,
                'record': 'double/2C8#',
                'symbol': '2C_8'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n04'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n05',
                'order': 32,
                'record': 'magnetic-double/2S16-C8#',
                'symbol': '2S_16(C_8)'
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
                {'corepresentation': '1E7h', 'multiplicity': 1}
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
                {'corepresentation': '1E1h', 'multiplicity': 1},
                {'corepresentation': '1E5h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E3', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1E7h',
            'symmetrized_cube': [
                {'corepresentation': '1E5h', 'multiplicity': 1},
                {'corepresentation': '1E7h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E1', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2C8#/character_table/irreps',
    'vector_corepresentations': 'magnetic/S16-C8#/corepresentations',
    'vector_products': 'magnetic/S16-C8#/fusion',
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
                'axial_even': {
                    'denominator': [1, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 2, 1, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 2, 1, 1]
                },
                'polar_odd': {
                    'denominator': [1, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 1]
                }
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
                'axial_even': {
                    'denominator': [1, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 2, 0, 0, 2, 0, 0, 2, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 1, 0, 2, 0, 0, 2, 0, 2, 2, 0, 0, 2, 2, 0, 0, 1, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 1, 0, 2, 0, 0, 2, 0, 2, 2, 0, 0, 2, 2, 0, 0, 1, 1]
                },
                'polar_odd': {
                    'denominator': [1, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 2, 0, 0, 2, 0, 0, 2, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 10, '2,1': 4, '2,2': 12, '3,1': 10},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 10, '2,1': 4, '2,2': 12, '3,1': 10},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 6, '1,3': 6, '2,1': 4, '2,2': 12, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 6, '2,2': 12, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E5h',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 16],
                    'numerator': [1, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 1, 0, 0, 2, 2, 0, 0, 2, 2, 0, 2, 0, 0, 2, 0, 1, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 1, 0, 0, 2, 2, 0, 0, 2, 2, 0, 2, 0, 0, 2, 0, 1, 1]
                },
                'polar_odd': {
                    'denominator': [1, 2, 16],
                    'numerator': [1, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 7, '1,2': 4, '1,3': 16, '2,1': 4, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 4, '1,3': 16, '2,1': 4, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 4, '2,2': 20, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 12, '2,2': 20, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E7h',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 16],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 2, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 1, 2, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 3, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 1, 2, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 3, 1]
                },
                'polar_odd': {
                    'denominator': [1, 2, 16],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 2, 1]
                }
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
                'axial_even': {
                    'denominator': [1, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 2, 1, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 2, 1, 1]
                },
                'polar_odd': {
                    'denominator': [1, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 1]
                }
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
                'axial_even': {
                    'denominator': [1, 2, 16],
                    'numerator': [2, 2, 2, 0, 0, 2, 2, 4, 4, 4, 2, 2, 0, 0, 2, 2, 2]
                },
                'axial_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [2, 6, 4, 4, 0, 0, 4, 4, 8, 6, 6, 2, 2, 2, 2, 6, 4, 2]
                },
                'polar_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [2, 6, 4, 4, 0, 0, 4, 4, 8, 6, 6, 2, 2, 2, 2, 6, 4, 2]
                },
                'polar_odd': {
                    'denominator': [1, 2, 16],
                    'numerator': [2, 2, 2, 0, 0, 2, 2, 4, 4, 4, 2, 2, 0, 0, 2, 2, 2]
                }
            }
        }
    ]
}
