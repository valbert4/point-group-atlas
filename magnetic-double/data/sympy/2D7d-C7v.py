# 2D7d-C7v (2D_7d(C_7v)): data/json/2D7d-C7v.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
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
            'class': 'S14',
            'element_order': 28,
            'inverse_class': 'bS14',
            'power_map': 'C7'
        },
        {
            'ambivalent': False,
            'class': 'bS14',
            'element_order': 28,
            'inverse_class': 'S14',
            'power_map': 'C7'
        },
        {
            'ambivalent': False,
            'class': 'S143',
            'element_order': 28,
            'inverse_class': 'bS143',
            'power_map': 'C73'
        },
        {
            'ambivalent': False,
            'class': 'bS143',
            'element_order': 28,
            'inverse_class': 'S143',
            'power_map': 'C73'
        },
        {
            'ambivalent': False,
            'class': 'S145',
            'element_order': 28,
            'inverse_class': 'bS145',
            'power_map': 'bC72'
        },
        {
            'ambivalent': False,
            'class': 'bS145',
            'element_order': 28,
            'inverse_class': 'S145',
            'power_map': 'bC72'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A1', 'A2', 'E1', 'E2', 'E3', 'E1h', 'E3h', 'E5h', '1E7h'],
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
                        'pointer': 'double/2C7v#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'double/2C7v#/clebsch_gordan/products/1/couplings/0',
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
                        'pointer': 'double/2C7v#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7v#/clebsch_gordan/products/3/couplings/0',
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
                        'phase': '1',
                        'pointer': 'double/2C7v#/clebsch_gordan/products/5/couplings/0',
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
                        'phase': '1',
                        'pointer': 'double/2C7v#/clebsch_gordan/products/6/couplings/0',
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
                        'phase': '1',
                        'pointer': 'double/2C7v#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': '1E7h',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E7h',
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
                'a': 'E1',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(4,7))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7v#/clebsch_gordan/products/10/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7v#/clebsch_gordan/products/11/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7v#/clebsch_gordan/products/12/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': '1E7h',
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,7))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,28))), 'i': 1, 'k': 2}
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
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,28))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(-1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,7))), 'i': 1, 'k': 2}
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
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(4,7))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7v#/clebsch_gordan/products/15/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,7))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7v#/clebsch_gordan/products/16/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': '1E7h',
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(2,7))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,28))), 'i': 1, 'k': 2}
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,28))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(-1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,7))), 'i': 1, 'k': 2}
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
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(4,7))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7v#/clebsch_gordan/products/20/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,7))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                                        'i': 1,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': '1E7h',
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,7))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,28))), 'i': 1, 'k': 2}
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,28))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(-1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,7))), 'i': 1, 'k': 2}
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
                        'N': (Rational(4,1) + Rational(2,1)*exp(2*pi*I*Rational(3,7)) + Rational(2,1)*exp(2*pi*I*Rational(4,7))),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(4,7))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(4,1) + Rational(2,1)*exp(2*pi*I*Rational(3,7)) + Rational(2,1)*exp(2*pi*I*Rational(4,7))),
                        'c': 'A2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(4,7))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(4,7))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7v#/clebsch_gordan/products/25/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(4,7))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7v#/clebsch_gordan/products/26/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                        'c': 'E2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(4,7))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7v#/clebsch_gordan/products/27/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': '1E7h',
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(4,7))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(9,28))), 'i': 1, 'k': 2}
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(9,28))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(4,7))), 'i': 1, 'k': 2}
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
                        'N': (Rational(4,1) + Rational(2,1)*exp(2*pi*I*Rational(2,7)) + Rational(2,1)*exp(2*pi*I*Rational(5,7))),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,7))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(4,1) + Rational(2,1)*exp(2*pi*I*Rational(2,7)) + Rational(2,1)*exp(2*pi*I*Rational(5,7))),
                        'c': 'A2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,7))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,7))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7v#/clebsch_gordan/products/30/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,7))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                        'c': 'E3',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(4,7))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(4,7))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': '1E7h',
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,7))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                                        'i': 1,
                                        'k': 2
                                    }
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
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                                        'i': 2,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,7))), 'i': 1, 'k': 2}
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
                        'N': (Rational(2,1) + Rational(-2,1)*exp(2*pi*I*Rational(2,7)) + Rational(-2,1)*exp(2*pi*I*Rational(3,7)) + Rational(-2,1)*exp(2*pi*I*Rational(4,7)) + Rational(-2,1)*exp(2*pi*I*Rational(5,7))),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(-2,1)*exp(2*pi*I*Rational(2,7)) + Rational(-2,1)*exp(2*pi*I*Rational(3,7)) + Rational(-2,1)*exp(2*pi*I*Rational(4,7)) + Rational(-2,1)*exp(2*pi*I*Rational(5,7))),
                        'c': 'A2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                        'c': 'E2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,7))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,7))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': '1E7h',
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
                                    {
                                        'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                                        'i': 2,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,28))), 'i': 1, 'k': 2}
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
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,28))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {
                                        'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                                        'i': 1,
                                        'k': 2
                                    }
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '1E7h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1',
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
                        'c': 'A1',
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
                (Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7))),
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
                Rational(0,1)
            ]
        ],
        'classes': [['E'], ['bE'], ['C7'], ['bC7'], ['C72'], ['bC72'], ['C73'], ['bC73'], ['sv', 'bsv']],
        'rows': [['E1h'], ['E3h'], ['E5h'], ['1E7h', '2E7h']]
    },
    'corepresentations': [
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [Rational(1,1), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,7)))]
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
                    [Rational(1,1), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,7)))]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E3h'
        },
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [Rational(1,1), Rational(0,1)],
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,7)))]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E5h'
        },
        {'case': 'c', 'indicator': 0, 'irrep': '1E7h', 'partner': '2E7h'}
    ],
    'frame': 'magnetic/D7d-C7v#/frame',
    'fusion': {
        'corepresentations': ['A1', 'A2', 'E1', 'E2', 'E3', 'E1h', 'E3h', 'E5h', '1E7h'],
        'products': [
            {'a': 'A1', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'E3h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'E5h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {
                'a': 'A1',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {'a': 'A2', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E3h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E5h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {
                'a': 'A2',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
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
                    {'corepresentation': '1E7h', 'multiplicity': 1}
                ]
            },
            {'a': 'E1', 'b': '1E7h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 2}]},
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
                    {'corepresentation': '1E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {'a': 'E2', 'b': '1E7h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 2}]},
            {
                'a': 'E3',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': '1E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E3h', 'multiplicity': 1}
                ]
            },
            {'a': 'E3', 'b': '1E7h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 2}]},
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
            {'a': 'E1h', 'b': '1E7h', 'terms': [{'corepresentation': 'E3', 'multiplicity': 2}]},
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
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
            {'a': 'E3h', 'b': '1E7h', 'terms': [{'corepresentation': 'E2', 'multiplicity': 2}]},
            {
                'a': 'E5h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E2', 'multiplicity': 1}
                ]
            },
            {'a': 'E5h', 'b': '1E7h', 'terms': [{'corepresentation': 'E1', 'multiplicity': 2}]},
            {
                'a': '1E7h',
                'b': '1E7h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 2},
                    {'corepresentation': 'A2', 'multiplicity': 2}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2D7d#',
        'H': 'double/2C7v#',
        'abstract_type': 'Z_4 x Dih(14)',
        'centralizer': {'normalizer_index': 28, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D7d-C7v#',
        'gap_smallgroup_id': [56, 4],
        'hermann_mauguin': "^d-7'm",
        'magnetic_type': 'III',
        'node': 'n14',
        'normalizer': {'index': 4, 'symbol': "2D_14h1'"},
        'symbol': '2D_7d(C_7v)',
        'symmetry_number': 'rotation/D7d#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 14},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 16}
            ],
            'real_form': 'non-split',
            'relation': {
                'degree': 32,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(1,1)},
                    {'exponents': [1, 2, 0], 'value': Rational(-1,1)},
                    {'exponents': [8, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2C7v#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 14}
                    ],
                    'irrep': 'A2',
                    'module': 'double/2C7v#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'c',
                    'irrep': '1E7h',
                    'module': 'double/2C7v#/invariants/binary/semi_invariants/1',
                    'partner': '2E7h'
                },
                {
                    'case': 'c',
                    'irrep': '2E7h',
                    'module': 'double/2C7v#/invariants/binary/semi_invariants/2',
                    'partner': '1E7h'
                }
            ]
        },
        'molien': {
            'irreps': 'double/2C7v#/invariants/molien/irreps',
            'levels': [
                {
                    'case': 'c',
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'hilbert_series': 'double/2C7v#/invariants/molien/levels/0/hilbert_series',
                    'members': ['1E7h', '2E7h']
                }
            ]
        },
        'two_vectors': 'magnetic/D7d-C7v#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D7d-C7v#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D7d-C7v.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E1h',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'A1u', 'multiplicity': 1},
                        {'irrep': 'E1u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [0, 2],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 0, 2, 0, 2]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 14],
                        'numerator': [1, 1, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 1, 0, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 14],
                        'numerator': [1, 0, 1, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 14],
                        'numerator': [0, 2, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 14],
                        'numerator': [0, 1, 1, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 2]
                    }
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
                        {'irrep': 'A1u', 'multiplicity': 1},
                        {'irrep': 'E3u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'electric-toroidal': [0, 2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 0, 1, 0, 3]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 1, 0, 1, 2]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 14],
                        'numerator': [1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 2, 0, 0, 0, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 14],
                        'numerator': [1, 0, 0, 0, 2, 0, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 14],
                        'numerator': [0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 0, 2, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 14],
                        'numerator': [0, 1, 0, 0, 2, 0, 0, 1, 1, 0, 1, 0, 1, 0, 1]
                    }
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
                        {'irrep': 'E2u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'electric-toroidal': [0, 2], 'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 0, 2, 0, 2]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 14],
                        'numerator': [1, 0, 0, 1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 14],
                        'numerator': [1, 0, 1, 0, 0, 0, 1, 1, 1, 0, 1, 0, 1, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 14],
                        'numerator': [0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 14],
                        'numerator': [0, 1, 1, 0, 0, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1]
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
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'A1u', 'multiplicity': 2},
                        {'irrep': 'A2u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 2,
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 2,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [0, 2],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [2, 0, 2, 0, 2]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 14],
                        'numerator': [1, 1, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 2]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 14],
                        'numerator': [2, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 0, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 14],
                        'numerator': [0, 2, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 14],
                        'numerator': [1, 1, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 0, 2]
                    }
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'A1u', 'multiplicity': 1},
                        {'irrep': 'E1u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [0, 2],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 0, 2, 0, 2]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 14],
                        'numerator': [1, 1, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 1, 0, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 14],
                        'numerator': [1, 0, 1, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 14],
                        'numerator': [0, 2, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 14],
                        'numerator': [0, 1, 1, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 2]
                    }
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
                        {'irrep': 'A1u', 'multiplicity': 2},
                        {'irrep': 'E1u', 'multiplicity': 2},
                        {'irrep': 'E2u', 'multiplicity': 1},
                        {'irrep': 'E3u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 6,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 2, 4, 4, 4]},
                    'electric-toroidal': {'count': [2, 1, 5, 2, 7]},
                    'magnetic': {'count': [0, 4, 2, 6, 2]},
                    'magnetic-toroidal': {'count': [0, 3, 3, 4, 5]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 14],
                        'numerator': [2, 2, 2, 2, 0, 2, 2, 4, 3, 3, 1, 2, 1, 3, 1, 2]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 14],
                        'numerator': [2, 1, 3, 1, 2, 1, 3, 3, 4, 2, 2, 0, 2, 2, 2, 2]
                    },
                    'magnetic': {
                        'denominator': [2, 14],
                        'numerator': [0, 4, 2, 2, 0, 2, 2, 4, 3, 3, 1, 2, 1, 3, 3]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 14],
                        'numerator': [0, 3, 3, 1, 2, 1, 3, 3, 4, 2, 2, 0, 2, 2, 4]
                    }
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': 'E1h',
            'terms': [
                {'irrep': 'A1g', 'multiplicity': 1},
                {'irrep': 'A1u', 'multiplicity': 1},
                {'irrep': 'E1u', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': 'E3h',
            'terms': [
                {'irrep': 'A1g', 'multiplicity': 1},
                {'irrep': 'A1u', 'multiplicity': 1},
                {'irrep': 'E3u', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': 'E5h',
            'terms': [
                {'irrep': 'A1g', 'multiplicity': 1},
                {'irrep': 'A1u', 'multiplicity': 1},
                {'irrep': 'E2u', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': '1E7h',
            'terms': [
                {'irrep': 'A1g', 'multiplicity': 1},
                {'irrep': 'A1u', 'multiplicity': 2},
                {'irrep': 'A2u', 'multiplicity': 1}
            ]
        }
    ],
    'monomorphism': {
        'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 43, 42, 45, 44, 47, 46, 49, 48, 51, 50, 53, 52, 55, 54]
    },
    'representative': 14,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C7', 'elements': [2, 4], 'sign': 1},
        {'class': 'bC7', 'elements': [3, 5], 'sign': 1},
        {'class': 'C72', 'elements': [6, 8], 'sign': 1},
        {'class': 'bC72', 'elements': [7, 9], 'sign': 1},
        {'class': 'C73', 'elements': [10, 12], 'sign': 1},
        {'class': 'bC73', 'elements': [11, 13], 'sign': 1},
        {'class': 'C2', 'elements': [14, 16, 18, 20, 22, 24, 26], 'sign': -1},
        {'class': 'bC2', 'elements': [15, 17, 19, 21, 23, 25, 27], 'sign': -1},
        {'class': 'i', 'elements': [28], 'sign': -1},
        {'class': 'bi', 'elements': [29], 'sign': -1},
        {'class': 'S14', 'elements': [30, 32], 'sign': -1},
        {'class': 'bS14', 'elements': [31, 33], 'sign': -1},
        {'class': 'S143', 'elements': [34, 36], 'sign': -1},
        {'class': 'bS143', 'elements': [35, 37], 'sign': -1},
        {'class': 'S145', 'elements': [38, 40], 'sign': -1},
        {'class': 'bS145', 'elements': [39, 41], 'sign': -1},
        {'class': 'sd', 'elements': [42, 44, 46, 48, 50, 52, 54], 'sign': 1},
        {'class': 'bsd', 'elements': [43, 45, 47, 49, 51, 53, 55], 'sign': 1}
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2D7d#/spin_orbitals',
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
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 's', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,56))), 'function': 's', 'twoMs': 1}
                                        ],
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
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_z', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,56))), 'function': 'p_z', 'twoMs': 1}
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
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(19,56))), 'function': 'p_x', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,56))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E3h',
                                'dim': 2,
                                'from': {'irrep': 'E3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_x', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,56))), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(15,56))), 'function': 'p_y', 'twoMs': 1}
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
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_z2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,56))), 'function': 'd_z2', 'twoMs': 1}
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
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,56))),
                                                'function': 'd_yz',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,56))), 'function': 'd_zx', 'twoMs': -1}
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
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_yz', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,56))), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(15,56))), 'function': 'd_zx', 'twoMs': 1}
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
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(15,56))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,56))), 'function': 'd_xy', 'twoMs': -1}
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
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,56)) + Rational(-1,1)*exp(2*pi*I*Rational(5,56)) + Rational(1,1)*exp(2*pi*I*Rational(9,56)) + Rational(-1,1)*exp(2*pi*I*Rational(13,56)) + Rational(1,1)*exp(2*pi*I*Rational(17,56)) + Rational(-1,1)*exp(2*pi*I*Rational(21,56))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(11,56))), 'function': 'd_xy', 'twoMs': 1}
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
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_z3', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,56))), 'function': 'f_z3', 'twoMs': 1}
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
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(19,56))),
                                                'function': 'f_xz2',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,56))),
                                                'function': 'f_yz2',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E3h',
                                'dim': 2,
                                'from': {'irrep': 'E3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xz2', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,56))), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(15,56))), 'function': 'f_yz2', 'twoMs': 1}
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
                                'corepresentation': 'E3h',
                                'dim': 2,
                                'from': {'irrep': 'E3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,56))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-2,1)*exp(2*pi*I*Rational(15,56))),
                                                'function': 'f_xyz',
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
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,56))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(2,1)*exp(2*pi*I*Rational(1,56)) + Rational(-2,1)*exp(2*pi*I*Rational(5,56)) + Rational(2,1)*exp(2*pi*I*Rational(9,56)) + Rational(-2,1)*exp(2*pi*I*Rational(13,56)) + Rational(2,1)*exp(2*pi*I*Rational(17,56)) + Rational(-2,1)*exp(2*pi*I*Rational(21,56))),
                                                'function': 'f_xyz',
                                                'twoMs': 1
                                            }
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
                                'corepresentation': 'E5h',
                                'dim': 2,
                                'from': {'irrep': 'E5hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(11,56))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,56)) + Rational(1,1)*exp(2*pi*I*Rational(5,56)) + Rational(-1,1)*exp(2*pi*I*Rational(9,56)) + Rational(1,1)*exp(2*pi*I*Rational(13,56)) + Rational(-1,1)*exp(2*pi*I*Rational(17,56)) + Rational(1,1)*exp(2*pi*I*Rational(21,56))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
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
                                            {'e': Rational(-1,1), 'function': 'f_x(x2-3y2)', 'twoMs': -1},
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            },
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
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {'e': Rational(1,1), 'function': 'f_y(3x2-y2)', 'twoMs': 1},
                                            {'e': Rational(-1,1), 'function': 'f_y(3x2-y2)', 'twoMs': -1}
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
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,56))), 'i': 2}]}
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
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(15,56))), 'i': 2}]}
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
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]},
                        {
                            'mu': 2,
                            'terms': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,56)) + Rational(-1,1)*exp(2*pi*I*Rational(5,56)) + Rational(1,1)*exp(2*pi*I*Rational(9,56)) + Rational(-1,1)*exp(2*pi*I*Rational(13,56)) + Rational(1,1)*exp(2*pi*I*Rational(17,56)) + Rational(-1,1)*exp(2*pi*I*Rational(21,56))),
                                    'i': 2
                                }
                            ]
                        }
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
                    'corepresentation': '1E7h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]}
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
                    'corepresentation': 'E1h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,56))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E1hu',
            'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E3h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(15,56))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E3hu',
            'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E5h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]},
                        {
                            'mu': 2,
                            'terms': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,56)) + Rational(1,1)*exp(2*pi*I*Rational(5,56)) + Rational(-1,1)*exp(2*pi*I*Rational(9,56)) + Rational(1,1)*exp(2*pi*I*Rational(13,56)) + Rational(-1,1)*exp(2*pi*I*Rational(17,56)) + Rational(1,1)*exp(2*pi*I*Rational(21,56))),
                                    'i': 2
                                }
                            ]
                        }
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
                    'corepresentation': '1E7h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': '1E7hu',
            'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,56))), 'twoM': 1}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,56))), 'twoM': 1}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(15,56))), 'twoM': 3}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,56))), 'twoM': 1}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(15,56))), 'twoM': 3}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,56)) + Rational(-1,1)*exp(2*pi*I*Rational(5,56)) + Rational(1,1)*exp(2*pi*I*Rational(9,56)) + Rational(-1,1)*exp(2*pi*I*Rational(13,56)) + Rational(1,1)*exp(2*pi*I*Rational(17,56)) + Rational(-1,1)*exp(2*pi*I*Rational(21,56))),
                                    'twoM': 5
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
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,56))), 'twoM': 1}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(15,56))), 'twoM': 3}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,56)) + Rational(1,1)*exp(2*pi*I*Rational(5,56)) + Rational(-1,1)*exp(2*pi*I*Rational(9,56)) + Rational(1,1)*exp(2*pi*I*Rational(13,56)) + Rational(-1,1)*exp(2*pi*I*Rational(17,56)) + Rational(1,1)*exp(2*pi*I*Rational(21,56))),
                                    'twoM': 5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(-1,1), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,56))), 'twoM': 1}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(15,56))), 'twoM': 3}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,56)) + Rational(-1,1)*exp(2*pi*I*Rational(5,56)) + Rational(1,1)*exp(2*pi*I*Rational(9,56)) + Rational(-1,1)*exp(2*pi*I*Rational(13,56)) + Rational(1,1)*exp(2*pi*I*Rational(17,56)) + Rational(-1,1)*exp(2*pi*I*Rational(21,56))),
                                    'twoM': 5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,56))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(1,1), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,56))), 'twoM': 1}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(15,56))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,56))), 'twoM': -11}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,56)) + Rational(1,1)*exp(2*pi*I*Rational(5,56)) + Rational(-1,1)*exp(2*pi*I*Rational(9,56)) + Rational(1,1)*exp(2*pi*I*Rational(13,56)) + Rational(-1,1)*exp(2*pi*I*Rational(17,56)) + Rational(1,1)*exp(2*pi*I*Rational(21,56))),
                                    'twoM': 5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(11,56))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(-1,1), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,56))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,56))), 'twoM': -13}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(15,56))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,56))), 'twoM': -11}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,56)) + Rational(-1,1)*exp(2*pi*I*Rational(5,56)) + Rational(1,1)*exp(2*pi*I*Rational(9,56)) + Rational(-1,1)*exp(2*pi*I*Rational(13,56)) + Rational(1,1)*exp(2*pi*I*Rational(17,56)) + Rational(-1,1)*exp(2*pi*I*Rational(21,56))),
                                    'twoM': 5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,56))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(1,1), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,56))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(19,56))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(19,56))), 'twoM': 15}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(15,56))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,56))), 'twoM': -11}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,56)) + Rational(1,1)*exp(2*pi*I*Rational(5,56)) + Rational(-1,1)*exp(2*pi*I*Rational(9,56)) + Rational(1,1)*exp(2*pi*I*Rational(13,56)) + Rational(-1,1)*exp(2*pi*I*Rational(17,56)) + Rational(1,1)*exp(2*pi*I*Rational(21,56))),
                                    'twoM': 5
                                }
                            ],
                            'mu': 2
                        }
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(11,56))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(-1,1), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,56))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,56))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,56))), 'twoM': 15}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(15,56))), 'twoM': 3}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,56))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,56))), 'twoM': 17}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,56)) + Rational(-1,1)*exp(2*pi*I*Rational(5,56)) + Rational(1,1)*exp(2*pi*I*Rational(9,56)) + Rational(-1,1)*exp(2*pi*I*Rational(13,56)) + Rational(1,1)*exp(2*pi*I*Rational(17,56)) + Rational(-1,1)*exp(2*pi*I*Rational(21,56))),
                                    'twoM': 5
                                }
                            ],
                            'mu': 2
                        }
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,56))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(1,1), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,56))), 'twoM': 1}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(19,56))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(19,56))), 'twoM': 15}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(15,56))), 'twoM': 3}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,56))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,56))), 'twoM': 17}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,56)) + Rational(1,1)*exp(2*pi*I*Rational(5,56)) + Rational(-1,1)*exp(2*pi*I*Rational(9,56)) + Rational(1,1)*exp(2*pi*I*Rational(13,56)) + Rational(-1,1)*exp(2*pi*I*Rational(17,56)) + Rational(1,1)*exp(2*pi*I*Rational(21,56))),
                                    'twoM': 5
                                }
                            ],
                            'mu': 2
                        }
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(11,56))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -19}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(11,56))), 'twoM': 19}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(-1,1), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,56))), 'twoM': 1}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,56))), 'twoM': -13}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,56))), 'twoM': 15}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(15,56))), 'twoM': 3}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,56))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,56))), 'twoM': 17}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,56)) + Rational(-1,1)*exp(2*pi*I*Rational(5,56)) + Rational(1,1)*exp(2*pi*I*Rational(9,56)) + Rational(-1,1)*exp(2*pi*I*Rational(13,56)) + Rational(1,1)*exp(2*pi*I*Rational(17,56)) + Rational(-1,1)*exp(2*pi*I*Rational(21,56))),
                                    'twoM': 5
                                }
                            ],
                            'mu': 2
                        }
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,56))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -19}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,56))), 'twoM': 19}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 7}, {'e': Rational(1,1), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 7}, {'q': [-1, 1], 'twoM': -7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 2,
                    'from': {'irrep': '1E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': 21}, {'e': Rational(1,1), 'twoM': -21}],
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': 21}, {'q': [-1, 1], 'twoM': -21}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2D7d#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            {'1E7h': 0, 'E1h': 1, 'E3h': 0, 'E5h': 0},
            {'1E7h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 0},
            {'1E7h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 1},
            {'1E7h': 1, 'E1h': 1, 'E3h': 1, 'E5h': 1},
            {'1E7h': 1, 'E1h': 1, 'E3h': 1, 'E5h': 2},
            {'1E7h': 1, 'E1h': 1, 'E3h': 2, 'E5h': 2},
            {'1E7h': 1, 'E1h': 2, 'E3h': 2, 'E5h': 2}
        ],
        'twoJ_max': 13,
        'u': [
            {'1E7h': 0, 'E1h': 1, 'E3h': 0, 'E5h': 0},
            {'1E7h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 0},
            {'1E7h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 1},
            {'1E7h': 1, 'E1h': 1, 'E3h': 1, 'E5h': 1},
            {'1E7h': 1, 'E1h': 1, 'E3h': 1, 'E5h': 2},
            {'1E7h': 1, 'E1h': 1, 'E3h': 2, 'E5h': 2},
            {'1E7h': 1, 'E1h': 2, 'E3h': 2, 'E5h': 2}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D7d-C7v#/subgroup_lattice',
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
                'centralizer': 'n08',
                'class_size': 7,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n08',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n08',
                'class_size': 7,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n08',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n08',
                'class_size': 7,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n08',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n05',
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
                'centralizer': 'n08',
                'class_size': 7,
                'covers': ['n01'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n08',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n07',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n15',
                'order': 7,
                'record': 'double/C7#',
                'symbol': 'C_7'
            },
            {
                'centralizer': 'n08',
                'class_size': 7,
                'covers': ['n04', 'n05', 'n06'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n08',
                'order': 8,
                'record': 'magnetic-double/2C2h-C1v#',
                'symbol': '2C_2h(C_1v)'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n01', 'n07'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n15',
                'order': 14,
                'record': 'double/2C7#',
                'symbol': '2C_7'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n02', 'n07'],
                'id': 'n10',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n15',
                'order': 14,
                'record': 'magnetic-double/D7-C7#',
                'symbol': 'D_7(C_7)'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n03', 'n07'],
                'id': 'n11',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n15',
                'order': 14,
                'record': 'magnetic-double/D7-C7#',
                'symbol': 'D_7(C_7)'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n04', 'n09', 'n10', 'n11'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n15',
                'order': 28,
                'record': 'magnetic-double/2D7-C7#',
                'symbol': '2D_7(C_7)'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n05', 'n09'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n15',
                'order': 28,
                'record': 'magnetic-double/2S14-C7#',
                'symbol': '2S_14(C_7)'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n06', 'n09'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n15',
                'order': 28,
                'record': 'double/2C7v#',
                'symbol': '2C_7v'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n08', 'n12', 'n13', 'n14'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n15',
                'order': 56,
                'record': 'magnetic-double/2D7d-C7v#',
                'symbol': '2D_7d(C_7v)'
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
                {'corepresentation': 'E5h', 'multiplicity': 1}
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
                {'corepresentation': 'E1h', 'multiplicity': 1},
                {'corepresentation': 'E5h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E2', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': '1E7h',
            'symmetrized_cube': [{'corepresentation': '1E7h', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A1', 'multiplicity': 1},
                {'corepresentation': 'A2', 'multiplicity': 2}
            ]
        }
    ],
    'unitary_irreps': 'double/2C7v#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D7d-C7v#/corepresentations',
    'vector_products': 'magnetic/D7d-C7v#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 7, '1,3': 2, '2,1': 5, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 3, '1,3': 9, '2,1': 7, '2,2': 6, '3,1': 9},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 7, '2,1': 3, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1h',
            'series': {
                'axial_even': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 1, 0, 1]
                },
                'polar_odd': {'denominator': [1, 2, 7], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 4, '1,3': 2, '2,1': 2, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 4, '2,1': 4, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 7, '2,1': 4, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 5, '2,1': 3, '2,2': 6, '3,1': 5},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E3h',
            'series': {
                'axial_even': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 14], 'numerator': [1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 0, 2]},
                'polar_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 2, 0, 0, 0, 1]
                },
                'polar_odd': {'denominator': [1, 2, 7], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 5, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 4, '2,1': 5, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 8, '2,1': 5, '2,2': 6, '3,1': 8},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 6, '2,1': 3, '2,2': 6, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E5h',
            'series': {
                'axial_even': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 0, 1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0, 1]
                },
                'polar_odd': {'denominator': [1, 2, 7], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 7, '1,3': 2, '2,1': 5, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 3, '1,3': 10, '2,1': 7, '2,2': 6, '3,1': 10},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 5, '1,3': 8, '2,1': 3, '2,2': 6, '3,1': 8},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E7h',
            'series': {
                'axial_even': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 2]
                },
                'polar_odd': {'denominator': [1, 2, 7], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 7, '1,3': 2, '2,1': 5, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 3, '1,3': 9, '2,1': 7, '2,2': 6, '3,1': 9},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 7, '2,1': 3, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 1, 0, 1]
                },
                'polar_odd': {'denominator': [1, 2, 7], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 5, '1,2': 17, '1,3': 13, '2,1': 13, '2,2': 23, '3,1': 13},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 17, '1,3': 17, '2,1': 17, '2,2': 23, '3,1': 17},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 9, '1,2': 12, '1,3': 25, '2,1': 17, '2,2': 23, '3,1': 25},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 13, '1,3': 21, '2,1': 12, '2,2': 23, '3,1': 21},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 7], 'numerator': [2, 1, 2, 1, 0, 1, 2, 1, 2]},
                'axial_odd': {
                    'denominator': [2, 2, 14],
                    'numerator': [2, 4, 2, 2, 0, 2, 2, 4, 3, 3, 1, 2, 1, 3, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [2, 2, 2, 2, 0, 2, 2, 4, 3, 3, 1, 2, 1, 3, 1, 2]
                },
                'polar_odd': {'denominator': [1, 2, 7], 'numerator': [2, 1, 1, 0, 0, 1, 1]}
            }
        }
    ]
}
