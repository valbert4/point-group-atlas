# 2D8d-D8 (2D_8d(D_8)): data/json/2D8d-D8.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': False,
            'class': 'S16',
            'element_order': 32,
            'inverse_class': 'bS16',
            'power_map': 'C8'
        },
        {
            'ambivalent': False,
            'class': 'bS16',
            'element_order': 32,
            'inverse_class': 'S16',
            'power_map': 'C8'
        },
        {
            'ambivalent': False,
            'class': 'S163',
            'element_order': 32,
            'inverse_class': 'bS163',
            'power_map': 'C83'
        },
        {
            'ambivalent': False,
            'class': 'bS163',
            'element_order': 32,
            'inverse_class': 'S163',
            'power_map': 'C83'
        },
        {
            'ambivalent': False,
            'class': 'S165',
            'element_order': 32,
            'inverse_class': 'bS165',
            'power_map': 'bC83'
        },
        {
            'ambivalent': False,
            'class': 'bS165',
            'element_order': 32,
            'inverse_class': 'S165',
            'power_map': 'bC83'
        },
        {
            'ambivalent': False,
            'class': 'S167',
            'element_order': 32,
            'inverse_class': 'bS167',
            'power_map': 'bC8'
        },
        {
            'ambivalent': False,
            'class': 'bS167',
            'element_order': 32,
            'inverse_class': 'S167',
            'power_map': 'bC8'
        },
        {
            'ambivalent': True,
            'class': 'sd',
            'element_order': 2,
            'inverse_class': 'sd',
            'power_map': 'E'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A1', 'A2', 'B1', 'E1', 'E2', 'E3', 'E1h', 'E3h', 'E5h', 'E7h'],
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
                        'pointer': 'double/2D8#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'double/2D8#/clebsch_gordan/products/1/couplings/0',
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
                        'pointer': 'double/2D8#/clebsch_gordan/products/2/couplings/0',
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
                        'pointer': 'double/2D8#/clebsch_gordan/products/3/couplings/0',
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
                        'pointer': 'double/2D8#/clebsch_gordan/products/4/couplings/0',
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
                        'pointer': 'double/2D8#/clebsch_gordan/products/5/couplings/0',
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
                        'pointer': 'double/2D8#/clebsch_gordan/products/6/couplings/0',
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
                        'pointer': 'double/2D8#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(-1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2, 'k': 1}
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(-1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2, 'k': 1}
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(-1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'i': 2, 'k': 1}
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(-1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'i': 2, 'k': 1}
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8#/clebsch_gordan/products/16/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8#/clebsch_gordan/products/17/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8#/clebsch_gordan/products/18/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8#/clebsch_gordan/products/20/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8#/clebsch_gordan/products/21/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8#/clebsch_gordan/products/24/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                        'c': 'E7h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'i': 1, 'k': 1}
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
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                        'c': 'E5h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                        'c': 'E3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'i': 1, 'k': 1}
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
                        'N': (Rational(4,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,16)) + Rational(2,1)*exp(2*pi*I*Rational(7,16))),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(4,1) + Rational(2,1)*exp(2*pi*I*Rational(1,16)) + Rational(-2,1)*exp(2*pi*I*Rational(7,16))),
                        'c': 'A2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8#/clebsch_gordan/products/28/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8#/clebsch_gordan/products/29/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E5h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                        'c': 'E2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8#/clebsch_gordan/products/30/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'B1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                        'c': 'E3',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E3h',
                'couplings': [
                    {
                        'N': (Rational(4,1) + Rational(-2,1)*exp(2*pi*I*Rational(3,16)) + Rational(2,1)*exp(2*pi*I*Rational(5,16))),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(4,1) + Rational(2,1)*exp(2*pi*I*Rational(3,16)) + Rational(-2,1)*exp(2*pi*I*Rational(5,16))),
                        'c': 'A2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8#/clebsch_gordan/products/32/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'B1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 1, 'k': 2}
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
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                        'c': 'E2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                        'c': 'E3',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1, 'k': 1}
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
                        'N': (Rational(4,1) + Rational(2,1)*exp(2*pi*I*Rational(3,16)) + Rational(-2,1)*exp(2*pi*I*Rational(5,16))),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(4,1) + Rational(-2,1)*exp(2*pi*I*Rational(3,16)) + Rational(2,1)*exp(2*pi*I*Rational(5,16))),
                        'c': 'A2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                        'c': 'E3',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'E2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E7h',
                'couplings': [
                    {
                        'N': (Rational(4,1) + Rational(2,1)*exp(2*pi*I*Rational(1,16)) + Rational(-2,1)*exp(2*pi*I*Rational(7,16))),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(4,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,16)) + Rational(2,1)*exp(2*pi*I*Rational(7,16))),
                        'c': 'A2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1, 'k': 1}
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                Rational(0,1),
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
                Rational(0,1),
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
                Rational(0,1),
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
                Rational(0,1),
                Rational(0,1)
            ]
        ],
        'classes': [['E'], ['bE'], ['C8'], ['bC8'], ['C4'], ['bC4'], ['C83'], ['bC83'], ['C2'], ['C2p', 'C2pp']],
        'rows': [['E1h'], ['E3h'], ['E5h'], ['E7h']]
    },
    'corepresentations': [
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(7,16)))],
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
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(5,16)))],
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
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(3,16)))],
                    [Rational(1,1), Rational(0,1)]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E5h'
        },
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,16)))],
                    [Rational(1,1), Rational(0,1)]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E7h'
        }
    ],
    'frame': 'magnetic/D8d-D8#/frame',
    'fusion': {
        'corepresentations': ['A1', 'A2', 'B1', 'E1', 'E2', 'E3', 'E1h', 'E3h', 'E5h', 'E7h'],
        'products': [
            {'a': 'A1', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'E3h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'E5h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'E7h', 'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E3h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E5h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E7h', 'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]},
            {'a': 'B1', 'b': 'E1h', 'terms': [{'corepresentation': 'E7h', 'multiplicity': 2}]},
            {'a': 'B1', 'b': 'E3h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 2}]},
            {'a': 'B1', 'b': 'E5h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 2}]},
            {'a': 'B1', 'b': 'E7h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 2}]},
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
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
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
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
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
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E3h', 'multiplicity': 1}
                ]
            },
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
                    {'corepresentation': 'B1', 'multiplicity': 1},
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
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
                    {'corepresentation': 'B1', 'multiplicity': 1},
                    {'corepresentation': 'E1', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E2', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E1', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2D8d#',
        'H': 'double/2D8#',
        'abstract_type': 'QD_64',
        'centralizer': {'normalizer_index': 32, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D8d-D8#',
        'gap_smallgroup_id': [64, 53],
        'hermann_mauguin': "^d-16'2m'",
        'magnetic_type': 'III',
        'node': 'n11',
        'normalizer': {'index': 4, 'symbol': "2D_16h1'"},
        'symbol': '2D_8d(D_8)',
        'symmetry_number': 'rotation/D8d#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                {
                    'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                    'degree': 16
                },
                {
                    'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 3}],
                    'degree': 18
                }
            ],
            'real_form': 'split',
            'relation': {
                'degree': 36,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(-1,1)},
                    {'exponents': [1, 2, 0], 'value': Rational(1,1)},
                    {'exponents': [9, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2D8#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 2
                        },
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 16}
                    ],
                    'irrep': 'A2',
                    'module': 'double/2D8#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'c',
                    'irrep': 'B1',
                    'module': 'double/2D8#/invariants/binary/semi_invariants/1',
                    'partner': 'B2'
                },
                {
                    'case': 'c',
                    'irrep': 'B2',
                    'module': 'double/2D8#/invariants/binary/semi_invariants/2',
                    'partner': 'B1'
                }
            ]
        },
        'molien': {'irreps': 'double/2D8#/invariants/molien/irreps', 'levels': []},
        'two_vectors': 'magnetic/D8d-D8#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D8d-D8#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D8d-D8.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E1h',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'B2', 'multiplicity': 1},
                        {'irrep': 'E1', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [2],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 2, 1, 2, 1]},
                    'electric-toroidal': {'count': [0, 0, 1, 0, 1]},
                    'magnetic': {'count': [1, 2, 1, 2, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 16],
                        'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 2, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 16],
                        'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 2, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E3h',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'B2', 'multiplicity': 1},
                        {'irrep': 'E3', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [1], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 2, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 1]},
                    'magnetic': {'count': [1, 1, 1, 2, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 16], 'numerator': [1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1]
                    },
                    'magnetic': {'denominator': [2, 16], 'numerator': [1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E5h',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'B2', 'multiplicity': 1},
                        {'irrep': 'E5', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [1], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 2]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 1, 0]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 16],
                        'numerator': [1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 16],
                        'numerator': [1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E7h',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'B2', 'multiplicity': 1},
                        {'irrep': 'E7', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {
                        'electric': [1, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1, 2],
                        'magnetic-toroidal': [1]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 2, 1, 2]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [1, 1, 2, 1, 2]},
                    'magnetic-toroidal': {'count': [0, 1, 0, 1, 0]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 16],
                        'numerator': [1, 1, 1, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 1, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 16],
                        'numerator': [1, 1, 1, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 1, 1, 1]
                    }
                }
            },
            {
                'dimension': 2,
                'kramers': False,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'B2', 'multiplicity': 1},
                        {'irrep': 'E1', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [2],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 2, 1, 2, 1]},
                    'electric-toroidal': {'count': [0, 0, 1, 0, 1]},
                    'magnetic': {'count': [1, 2, 1, 2, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 16],
                        'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 2, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 16],
                        'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 2, 1]
                    }
                }
            },
            {
                'dimension': 4,
                'kramers': False,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 2},
                        {'irrep': 'B2', 'multiplicity': 2},
                        {'irrep': 'E1', 'multiplicity': 2},
                        {'irrep': 'E2', 'multiplicity': 1},
                        {'irrep': 'E3', 'multiplicity': 1},
                        {'irrep': 'E6', 'multiplicity': 1},
                        {'irrep': 'E7', 'multiplicity': 1}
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
                    'electric': {'count': [2, 4, 4, 6, 4]},
                    'electric-toroidal': {'count': [0, 1, 3, 2, 4]},
                    'magnetic': {'count': [2, 4, 4, 6, 4]},
                    'magnetic-toroidal': {'count': [0, 1, 3, 2, 4]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 16],
                        'numerator': [2, 4, 2, 2, 0, 0, 2, 2, 4, 3, 3, 1, 1, 1, 1, 3, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 1, 3, 1, 1, 1, 1, 3, 3, 4, 2, 2, 0, 0, 2, 2, 4, 2]
                    },
                    'magnetic': {
                        'denominator': [2, 16],
                        'numerator': [2, 4, 2, 2, 0, 0, 2, 2, 4, 3, 3, 1, 1, 1, 1, 3, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 1, 3, 1, 1, 1, 1, 3, 3, 4, 2, 2, 0, 0, 2, 2, 4, 2]
                    }
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': 'E1h',
            'terms': [
                {'irrep': 'A1', 'multiplicity': 1},
                {'irrep': 'B2', 'multiplicity': 1},
                {'irrep': 'E1', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': 'E3h',
            'terms': [
                {'irrep': 'A1', 'multiplicity': 1},
                {'irrep': 'B2', 'multiplicity': 1},
                {'irrep': 'E3', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': 'E5h',
            'terms': [
                {'irrep': 'A1', 'multiplicity': 1},
                {'irrep': 'B2', 'multiplicity': 1},
                {'irrep': 'E5', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': 'E7h',
            'terms': [
                {'irrep': 'A1', 'multiplicity': 1},
                {'irrep': 'B2', 'multiplicity': 1},
                {'irrep': 'E7', 'multiplicity': 1}
            ]
        }
    ],
    'monomorphism': {
        'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 20, 21, 24, 25, 28, 29, 18, 19, 22, 23, 26, 27, 30, 31]
    },
    'representative': 32,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C8', 'elements': [2, 4], 'sign': 1},
        {'class': 'bC8', 'elements': [3, 5], 'sign': 1},
        {'class': 'C4', 'elements': [6, 8], 'sign': 1},
        {'class': 'bC4', 'elements': [7, 9], 'sign': 1},
        {'class': 'C83', 'elements': [10, 12], 'sign': 1},
        {'class': 'bC83', 'elements': [11, 13], 'sign': 1},
        {'class': 'C2', 'elements': [14, 15], 'sign': 1},
        {
            'class': 'C2p',
            'elements': [16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31],
            'sign': 1
        },
        {'class': 'S16', 'elements': [32, 34], 'sign': -1},
        {'class': 'bS16', 'elements': [33, 35], 'sign': -1},
        {'class': 'S163', 'elements': [36, 38], 'sign': -1},
        {'class': 'bS163', 'elements': [37, 39], 'sign': -1},
        {'class': 'S165', 'elements': [40, 42], 'sign': -1},
        {'class': 'bS165', 'elements': [41, 43], 'sign': -1},
        {'class': 'S167', 'elements': [44, 46], 'sign': -1},
        {'class': 'bS167', 'elements': [45, 47], 'sign': -1},
        {
            'class': 'sd',
            'elements': [48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63],
            'sign': -1
        }
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2D8d#/spin_orbitals',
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
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'function': 's', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'function': 's', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A1'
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
                                'from': {'irrep': 'E15h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'function': 'p_z', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(23,64))), 'function': 'p_z', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B2'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E15h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,64))), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'function': 'p_x', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,64))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E3h',
                                'dim': 2,
                                'from': {'irrep': 'E13h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'function': 'p_x', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(21,64))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,64))), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(21,64))), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E1'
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
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))),
                                                'function': 'd_z2',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'function': 'd_z2', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A1'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E3h',
                                'dim': 2,
                                'from': {'irrep': 'E3h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(21,64))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,64))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-2,1)*exp(2*pi*I*Rational(21,64))),
                                                'function': 'd_xy',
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
                                'from': {'irrep': 'E5h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(3,64))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(3,64))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E2'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,64))), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(23,64))), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,64))), 'function': 'd_yz', 'twoMs': -1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))),
                                                'function': 'd_zx',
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
                                'from': {'irrep': 'E3h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(21,64))),
                                                'function': 'd_yz',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(21,64))), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E7'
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
                                'from': {'irrep': 'E15h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))),
                                                'function': 'f_z3',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(23,64))), 'function': 'f_z3', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B2'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E15h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))),
                                                'function': 'f_xz2',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,64))), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))),
                                                'function': 'f_xz2',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,64))), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E3h',
                                'dim': 2,
                                'from': {'irrep': 'E13h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'function': 'f_xz2', 'twoMs': -1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(21,64))),
                                                'function': 'f_yz2',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,64))), 'function': 'f_xz2', 'twoMs': 1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(21,64))),
                                                'function': 'f_yz2',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E1'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E5h',
                                'dim': 2,
                                'from': {'irrep': 'E11h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,64))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(3,64))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E7h',
                                'dim': 2,
                                'from': {'irrep': 'E9h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,64))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(17,64))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,64))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(17,64))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E3'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E3h',
                                'dim': 2,
                                'from': {'irrep': 'E13h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-2,1)*exp(2*pi*I*Rational(21,64))),
                                                'function': 'f_xyz',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(2,1)*exp(2*pi*I*Rational(21,64))),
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
                                'from': {'irrep': 'E11h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-2,1)*exp(2*pi*I*Rational(3,64))),
                                                'function': 'f_xyz',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(19,64))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(3,64))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E6'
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
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E1h',
            'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E3h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E3h',
            'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E5h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E5h',
            'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E7h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,64))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,64))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E7h',
            'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E7h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(17,64))), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(17,64))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E9h',
            'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E5h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,64))), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,64))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E11h',
            'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E3h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(21,64))), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(21,64))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E13h',
            'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,64))), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,64))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E15h',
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
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(19,64))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,64))), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,64))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,64))), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,64))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(17,64))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(17,64))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(19,64))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E11h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,64))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,64))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,64))), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,64))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(17,64))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(17,64))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E13h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(21,64))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(21,64))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E11h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,64))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,64))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,64))), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,64))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(17,64))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(17,64))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E15h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,64))), 'twoM': 15}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,64))), 'twoM': -15}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E13h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(21,64))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(21,64))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(19,64))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E11h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,64))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,64))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,64))), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,64))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(17,64))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(17,64))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E15h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,64))), 'twoM': 15}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,64))), 'twoM': -15}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E15h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,64))), 'twoM': -17}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,64))), 'twoM': 17}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E13h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(21,64))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(21,64))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E11h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,64))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,64))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,64))), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,64))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(17,64))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(17,64))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E15h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,64))), 'twoM': 15}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,64))), 'twoM': -15}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E15h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,64))), 'twoM': -17}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,64))), 'twoM': 17}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E13h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(21,64))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(21,64))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E13h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(21,64))), 'twoM': -19}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(21,64))), 'twoM': 19}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(19,64))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E11h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,64))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,64))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,64))), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,64))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(17,64))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(17,64))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(23,64))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E15h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,64))), 'twoM': 15}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,64))), 'twoM': -15}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E15h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,64))), 'twoM': -17}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,64))), 'twoM': 17}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,64))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E13h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(21,64))), 'twoM': 13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(21,64))), 'twoM': -13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E13h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(21,64))), 'twoM': -19}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(21,64))), 'twoM': 19}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(19,64))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E11h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,64))), 'twoM': 11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,64))), 'twoM': -11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E5h',
                    'dim': 2,
                    'from': {'irrep': 'E11h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,64))), 'twoM': -21}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,64))), 'twoM': 21}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,64))), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,64))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E7h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(17,64))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(17,64))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2D8d#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            {'E1h': 1, 'E3h': 0, 'E5h': 0, 'E7h': 0},
            {'E1h': 1, 'E3h': 1, 'E5h': 0, 'E7h': 0},
            {'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 0},
            {'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1},
            {'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 2},
            {'E1h': 1, 'E3h': 1, 'E5h': 2, 'E7h': 2},
            {'E1h': 1, 'E3h': 2, 'E5h': 2, 'E7h': 2}
        ],
        'twoJ_max': 13,
        'u': [
            {'E1h': 1, 'E3h': 0, 'E5h': 0, 'E7h': 0},
            {'E1h': 1, 'E3h': 1, 'E5h': 0, 'E7h': 0},
            {'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 0},
            {'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1},
            {'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 2},
            {'E1h': 1, 'E3h': 1, 'E5h': 2, 'E7h': 2},
            {'E1h': 1, 'E3h': 2, 'E5h': 2, 'E7h': 2}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D8d-D8#/subgroup_lattice',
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
                'centralizer': 'n05',
                'class_size': 16,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n05',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n03',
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
                'centralizer': 'n04',
                'class_size': 8,
                'covers': ['n01'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n07',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n05',
                'class_size': 8,
                'covers': ['n01', 'n02'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n08',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n03'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 8,
                'record': 'double/2C4#',
                'symbol': '2C_4'
            },
            {
                'centralizer': 'n01',
                'class_size': 4,
                'covers': ['n03', 'n04'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n10',
                'order': 8,
                'record': 'double/2D2#',
                'symbol': '2D_2'
            },
            {
                'centralizer': 'n01',
                'class_size': 4,
                'covers': ['n03', 'n05'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n11',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n06'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n15',
                'order': 16,
                'record': 'double/2C8#',
                'symbol': '2C_8'
            },
            {
                'centralizer': 'n01',
                'class_size': 2,
                'covers': ['n06', 'n07'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n12',
                'order': 16,
                'record': 'double/2D4#',
                'symbol': '2D_4'
            },
            {
                'centralizer': 'n01',
                'class_size': 2,
                'covers': ['n06', 'n08'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n14',
                'order': 16,
                'record': 'magnetic-double/2C4v-C4#',
                'symbol': '2C_4v(C_4)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n09', 'n10'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n10',
                'normal': True,
                'normalizer': 'n15',
                'order': 32,
                'record': 'double/2D8#',
                'symbol': '2D_8'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n09'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n15',
                'order': 32,
                'record': 'magnetic-double/2S16-C8#',
                'symbol': '2S_16(C_8)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n09', 'n11'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n15',
                'order': 32,
                'record': 'magnetic-double/2C8v-C8#',
                'symbol': '2C_8v(C_8)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n12', 'n13', 'n14'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': True,
                'normalizer': 'n15',
                'order': 64,
                'record': 'magnetic-double/2D8d-D8#',
                'symbol': '2D_8d(D_8)'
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
                {'corepresentation': 'E7h', 'multiplicity': 1}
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
                {'corepresentation': 'E3', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E7h',
            'symmetrized_cube': [
                {'corepresentation': 'E5h', 'multiplicity': 1},
                {'corepresentation': 'E7h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E1', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2D8#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D8d-D8#/corepresentations',
    'vector_products': 'magnetic/D8d-D8#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 1, '1,3': 7, '2,1': 7, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 7, '1,3': 7, '2,1': 1, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 1, 2, 2, 1, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 1, 2, 2, 1, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 4, '2,1': 4, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 4, '2,1': 4, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 4, '2,1': 4, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 4, '1,3': 4, '2,1': 1, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E3h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 6, '2,1': 3, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 6, '2,1': 3, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 2, '2,1': 3, '2,2': 8, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 2, '2,2': 8, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E5h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 4, '1,2': 3, '1,3': 9, '2,1': 3, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 4, '1,2': 3, '1,3': 9, '2,1': 3, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 5, '1,3': 2, '2,1': 3, '2,2': 12, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 5, '2,2': 12, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E7h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 1, 1, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 1, 1, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 1, '1,3': 7, '2,1': 7, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 7, '1,3': 7, '2,1': 1, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 1, 2, 2, 1, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 1, 2, 2, 1, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 7, '1,2': 17, '1,3': 17, '2,1': 17, '2,2': 23, '3,1': 17},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 17, '1,3': 17, '2,1': 17, '2,2': 23, '3,1': 17},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 8, '1,3': 20, '2,1': 17, '2,2': 23, '3,1': 20},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 17, '1,3': 20, '2,1': 8, '2,2': 23, '3,1': 20},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [2, 1, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 1, 2]
                },
                'axial_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [2, 4, 2, 2, 0, 0, 2, 2, 4, 3, 3, 1, 1, 1, 1, 3, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [2, 4, 2, 2, 0, 0, 2, 2, 4, 3, 3, 1, 1, 1, 1, 3, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [2, 1, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 1, 2]
                }
            }
        }
    ]
}
