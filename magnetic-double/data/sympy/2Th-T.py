# 2Th-T (2T_h(T)): data/json/2Th-T.json as a Python dict of SymPy values.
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
        },
        {
            'ambivalent': True,
            'class': 'sh',
            'element_order': 2,
            'inverse_class': 'sh',
            'power_map': 'E'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A', '1E', 'T', 'E1h', '1G3h'],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2T#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1G3h',
                'couplings': [
                    {
                        'c': '1G3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2T#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': '1G3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2T#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E',
                'b': '1G3h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 4}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 3}, {'e': Rational(-1,1), 'i': 2, 'k': 2}]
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 4},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 3},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1G3h',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 4}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 3}]},
                            {'mu': 3, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]},
                            {'mu': 4, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2T#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': '1G3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2T#/clebsch_gordan/products/9/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T',
                'b': '1G3h',
                'couplings': [
                    {
                        'N': Rational(6,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 1, 'k': 3},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 2
                                    },
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 3},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 1},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 4}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': Rational(1,1), 'i': 1, 'k': 4},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    },
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 4},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(6,1),
                        'c': 'E1h',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 3},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 3},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 3, 'k': 1},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 3,
                                        'k': 4
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 4},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 4},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 3, 'k': 2},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 3,
                                        'k': 3
                                    }
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'c': '1G3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2T#/clebsch_gordan/products/10/couplings/1',
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(3,1),
                        'c': '1G3h',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 3},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 3
                                    },
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 4}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(-1,1), 'i': 1, 'k': 4},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 4
                                    },
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 3}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': Rational(-1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 1},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 2}
                                ]
                            },
                            {
                                'mu': 4,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 1}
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
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2T#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2T#/clebsch_gordan/products/12/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': '1G3h',
                'couplings': [
                    {
                        'c': '1E',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2T#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(4,1),
                        'c': 'T',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': Rational(1,1), 'i': 1, 'k': 4},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 2},
                                    {'e': Rational(1,1), 'i': 2, 'k': 3}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 1
                                    },
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1, 'k': 4},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 2
                                    },
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 3}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 3},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 4}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(4,1),
                        'c': 'T',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 4},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 3}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 4},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 3}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1, 'k': 2},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 3
                                    },
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 1},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 4
                                    }
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1G3h',
                'b': '1G3h',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 3},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 4},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 3, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 4, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': Rational(4,1),
                        'c': 'A',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 3},
                                    {'e': Rational(1,1), 'i': 2, 'k': 4},
                                    {'e': Rational(-1,1), 'i': 3, 'k': 1},
                                    {'e': Rational(-1,1), 'i': 4, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'N': Rational(2,1),
                        'c': '1E',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 3, 'k': 4}, {'e': Rational(-1,1), 'i': 4, 'k': 3}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(4,1),
                        'c': 'T',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 2},
                                    {'e': Rational(1,1), 'i': 3, 'k': 3},
                                    {'e': Rational(-1,1), 'i': 4, 'k': 4}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 2},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 3,
                                        'k': 3
                                    },
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 4,
                                        'k': 4
                                    }
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 4},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 4, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric, row order'
                    },
                    {
                        'N': Rational(4,1),
                        'c': 'T',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 3, 'k': 3},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 4, 'k': 4}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 3},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 4, 'k': 4}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    },
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 3, 'k': 4},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 4, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric, row order'
                    },
                    {
                        'N': Rational(4,1),
                        'c': 'T',
                        'kappa': 3,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 4},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 3},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 3, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 4, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 4},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 3},
                                    {'e': Rational(-1,1), 'i': 3, 'k': 2},
                                    {'e': Rational(1,1), 'i': 4, 'k': 1}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 3},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 4},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 3, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 4, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric, row order'
                    },
                    {
                        'N': Rational(4,1),
                        'c': 'T',
                        'kappa': 4,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 4},
                                    {'e': Rational(1,1), 'i': 2, 'k': 3},
                                    {'e': Rational(-1,1), 'i': 3, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 4, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 4},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 3},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 3, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 4, 'k': 1}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 3},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 4},
                                    {'e': Rational(-1,1), 'i': 3, 'k': 1},
                                    {'e': Rational(1,1), 'i': 4, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [
            [Rational(2,1), Rational(-2,1), Rational(1,1), Rational(-1,1), Rational(0,1)],
            [Rational(4,1), Rational(-4,1), Rational(-1,1), Rational(1,1), Rational(0,1)]
        ],
        'classes': [['E'], ['bE'], ['C3', 'C32'], ['bC3', 'bC32'], ['C2']],
        'rows': [['E1h'], ['1G3h', '2G3h']]
    },
    'corepresentations': [
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [[Rational(0,1), Rational(-1,1)], [Rational(1,1), Rational(0,1)]]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E1h'
        },
        {'case': 'c', 'indicator': 0, 'irrep': '1G3h', 'partner': '2G3h'}
    ],
    'frame': 'magnetic/Th-T#/frame',
    'fusion': {
        'corepresentations': ['A', '1E', 'T', 'E1h', '1G3h'],
        'products': [
            {'a': 'A', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1G3h', 'terms': [{'corepresentation': '1G3h', 'multiplicity': 1}]},
            {'a': '1E', 'b': 'E1h', 'terms': [{'corepresentation': '1G3h', 'multiplicity': 1}]},
            {
                'a': '1E',
                'b': '1G3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 2},
                    {'corepresentation': '1G3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': '1G3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T',
                'b': '1G3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 2},
                    {'corepresentation': '1G3h', 'multiplicity': 2}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 1},
                    {'corepresentation': 'T', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': '1G3h',
                'terms': [
                    {'corepresentation': '1E', 'multiplicity': 1},
                    {'corepresentation': 'T', 'multiplicity': 2}
                ]
            },
            {
                'a': '1G3h',
                'b': '1G3h',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E', 'multiplicity': 1},
                    {'corepresentation': 'T', 'multiplicity': 4}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2Th#',
        'H': 'double/2T#',
        'abstract_type': '((Z_4 x Z_2) : Z_2) : Z_3',
        'centralizer': {'normalizer_index': 24, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/Th-T#',
        'gap_smallgroup_id': [48, 33],
        'hermann_mauguin': "^dm'-3'",
        'magnetic_type': 'III',
        'node': 'n16',
        'normalizer': {'index': 4, 'symbol': "2O_h1'"},
        'symbol': '2T_h(T)',
        'symmetry_number': 'rotation/Th#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 6},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 8},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 12}
            ],
            'real_form': 'non-split',
            'relation': {
                'degree': 24,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(1,1)},
                    {'exponents': [0, 3, 0], 'value': Rational(-1,1)},
                    {'exponents': [4, 0, 0], 'value': Rational(108,1)}
                ]
            },
            'ring': 'double/2T#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'c',
                    'irrep': '1E',
                    'module': 'double/2T#/invariants/binary/semi_invariants/0',
                    'partner': '2E'
                },
                {
                    'case': 'c',
                    'irrep': '2E',
                    'module': 'double/2T#/invariants/binary/semi_invariants/1',
                    'partner': '1E'
                }
            ]
        },
        'higher': [
            {
                'case': 'c',
                'corepresentation': '1G3h',
                'dim': 4,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                    {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 4},
                    {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 4},
                    {'components': [{'e': Rational(1,1), 'generator': 4}], 'degree': 4},
                    {'components': [{'e': Rational(1,1), 'generator': 5}], 'degree': 4},
                    {'components': [{'e': Rational(1,1), 'generator': 6}], 'degree': 6},
                    {'components': [{'e': Rational(1,1), 'generator': 7}], 'degree': 6},
                    {'components': [{'e': Rational(1,1), 'generator': 8}], 'degree': 6}
                ],
                'members': ['1G3h', '2G3h'],
                'same_as': 'magnetic-double/2T-1p#/invariants/higher/0/ring'
            }
        ],
        'molien': {
            'irreps': 'double/2T#/invariants/molien/irreps',
            'levels': [
                {
                    'case': 'c',
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'hilbert_series': 'double/2T#/invariants/molien/levels/0/hilbert_series',
                    'members': ['1G3h', '2G3h']
                }
            ]
        },
        'two_vectors': 'magnetic/Th-T#/invariants/two_vectors',
        'vector_pairs': 'magnetic/Th-T#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2Th-T.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E1h',
                'operators': {
                    'terms': [{'irrep': 'Ag', 'multiplicity': 1}, {'irrep': 'Tu', 'multiplicity': 1}]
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
                    'electric': {'count': [1, 1, 0, 2, 1]},
                    'electric-toroidal': {'count': [0, 0, 1, 1, 2]},
                    'magnetic': {'count': [1, 1, 0, 2, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 1, 2]}
                },
                'series': {
                    'electric': {'denominator': [4, 6], 'numerator': [1, 1, 0, 2, 0, 2, 1, 1]},
                    'electric-toroidal': {'denominator': [4, 6], 'numerator': [0, 0, 1, 1, 2, 0, 2, 0, 1, 1]},
                    'magnetic': {'denominator': [4, 6], 'numerator': [1, 1, 0, 2, 0, 2, 1, 1]},
                    'magnetic-toroidal': {'denominator': [4, 6], 'numerator': [0, 0, 1, 1, 2, 0, 2, 0, 1, 1]}
                }
            },
            {
                'blocks': ['1G3h', '2G3h'],
                'case': 'c',
                'dimension': 4,
                'kramers': True,
                'level': '1G3h',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': '1Eg', 'multiplicity': 1},
                        {'irrep': 'Tg', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 1},
                        {'irrep': 'Tu', 'multiplicity': 3}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 9,
                    'splits_first_order': {
                        'electric': [1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 3, 3, 7, 5]},
                    'electric-toroidal': {'count': [1, 1, 3, 3, 7]},
                    'magnetic': {'count': [1, 3, 3, 7, 5]},
                    'magnetic-toroidal': {'count': [1, 1, 3, 3, 7]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 3, 2, 4, 2, 2, 1, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [1, 1, 2, 2, 4, 2, 3, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [1, 3, 2, 4, 2, 2, 1, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [1, 1, 2, 2, 4, 2, 3, 1]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [{'irrep': 'Ag', 'multiplicity': 1}, {'irrep': 'Tu', 'multiplicity': 1}]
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
                    'electric': {'count': [1, 1, 0, 2, 1]},
                    'electric-toroidal': {'count': [0, 0, 1, 1, 2]},
                    'magnetic': {'count': [1, 1, 0, 2, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 1, 2]}
                },
                'series': {
                    'electric': {'denominator': [4, 6], 'numerator': [1, 1, 0, 2, 0, 2, 1, 1]},
                    'electric-toroidal': {'denominator': [4, 6], 'numerator': [0, 0, 1, 1, 2, 0, 2, 0, 1, 1]},
                    'magnetic': {'denominator': [4, 6], 'numerator': [1, 1, 0, 2, 0, 2, 1, 1]},
                    'magnetic-toroidal': {'denominator': [4, 6], 'numerator': [0, 0, 1, 1, 2, 0, 2, 0, 1, 1]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': '1Eg', 'multiplicity': 1},
                        {'irrep': 'Tg', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 1},
                        {'irrep': 'Tu', 'multiplicity': 3}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 9,
                    'splits_first_order': {
                        'electric': [1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 3, 3, 7, 5]},
                    'electric-toroidal': {'count': [1, 1, 3, 3, 7]},
                    'magnetic': {'count': [1, 3, 3, 7, 5]},
                    'magnetic-toroidal': {'count': [1, 1, 3, 3, 7]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 3, 2, 4, 2, 2, 1, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [1, 1, 2, 2, 4, 2, 3, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [1, 3, 2, 4, 2, 2, 1, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [1, 1, 2, 2, 4, 2, 3, 1]}
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': 'E1h',
            'terms': [{'irrep': 'Ag', 'multiplicity': 1}, {'irrep': 'Tu', 'multiplicity': 1}]
        },
        {
            'corepresentation': '1G3h',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'irrep': '1Eg', 'multiplicity': 1},
                {'irrep': 'Tg', 'multiplicity': 1},
                {'irrep': 'Au', 'multiplicity': 1},
                {'irrep': 'Tu', 'multiplicity': 3}
            ]
        }
    ],
    'monomorphism': {
        'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]
    },
    'representative': 24,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C3', 'elements': [2, 4, 6, 8], 'sign': 1},
        {'class': 'bC3', 'elements': [3, 5, 7, 9], 'sign': 1},
        {'class': 'C32', 'elements': [10, 12, 14, 16], 'sign': 1},
        {'class': 'bC32', 'elements': [11, 13, 15, 17], 'sign': 1},
        {'class': 'C2', 'elements': [18, 19, 20, 21, 22, 23], 'sign': 1},
        {'class': 'i', 'elements': [24], 'sign': -1},
        {'class': 'bi', 'elements': [25], 'sign': -1},
        {'class': 'S6', 'elements': [26, 28, 30, 32], 'sign': -1},
        {'class': 'bS6', 'elements': [27, 29, 31, 33], 'sign': -1},
        {'class': 'S65', 'elements': [34, 36, 38, 40], 'sign': -1},
        {'class': 'bS65', 'elements': [35, 37, 39, 41], 'sign': -1},
        {'class': 'sh', 'elements': [42, 43, 44, 45, 46, 47], 'sign': -1}
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2Th#/spin_orbitals',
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
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'p_x', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_y', 'twoMs': -1},
                                            {'e': Rational(1,1), 'function': 'p_z', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_y', 'twoMs': 1},
                                            {'e': Rational(-1,1), 'function': 'p_z', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1G3h',
                                'dim': 4,
                                'from': {'irrep': '1G3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'p_x', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'function': 'p_y', 'twoMs': -1},
                                            {
                                                'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'p_z',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'function': 'p_y', 'twoMs': 1},
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'p_z',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'p_x', 'twoMs': 1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                                'function': 'p_y',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'function': 'p_z', 'twoMs': -1}
                                        ],
                                        'mu': 3
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'function': 'p_x', 'twoMs': -1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                                'function': 'p_y',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'function': 'p_z', 'twoMs': 1}
                                        ],
                                        'mu': 4
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'Tu'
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
                                'corepresentation': '1G3h',
                                'dim': 4,
                                'from': {'irrep': '1G3hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_z2', 'twoMs': 1},
                                            {
                                                'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_z2', 'twoMs': -1},
                                            {
                                                'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_z2', 'twoMs': -1},
                                            {
                                                'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 3
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'function': 'd_z2', 'twoMs': 1},
                                            {
                                                'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 4
                                    }
                                ]
                            }
                        ],
                        'orbital_id': '1Eg',
                        'partner': '2Eg'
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
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_yz', 'twoMs': -1},
                                            {'e': Rational(-1,1), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': Rational(1,1), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1G3h',
                                'dim': 4,
                                'from': {'irrep': '1G3hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_xy', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'function': 'd_yz', 'twoMs': -1},
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                                'function': 'd_zx',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'function': 'd_xy', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'function': 'd_yz', 'twoMs': 1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                                'function': 'd_zx',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_xy', 'twoMs': -1},
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'd_yz',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 3
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'function': 'd_xy', 'twoMs': 1},
                                            {
                                                'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'd_yz',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 4
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'Tg'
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
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xyz', 'twoMs': -1}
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
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(2,1), 'function': 'f_z3', 'twoMs': 1},
                                            {'e': (Rational(-3,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': -1},
                                            {'e': Rational(-6,1), 'function': 'f_z(x2-y2)', 'twoMs': 1},
                                            {'e': Rational(4,1), 'function': 'f_x(x2-3y2)', 'twoMs': -1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-2,1), 'function': 'f_z3', 'twoMs': -1},
                                            {'e': (Rational(3,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': 1},
                                            {'e': Rational(6,1), 'function': 'f_z(x2-y2)', 'twoMs': -1},
                                            {'e': Rational(4,1), 'function': 'f_x(x2-3y2)', 'twoMs': 1},
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(2,1), 'function': 'f_z3', 'twoMs': 1},
                                            {'e': Rational(-4,1), 'function': 'f_xz2', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': -1},
                                            {'e': Rational(10,1), 'function': 'f_z(x2-y2)', 'twoMs': 1},
                                            {
                                                'e': (Rational(-5,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-2,1), 'function': 'f_z3', 'twoMs': -1},
                                            {'e': Rational(-4,1), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_yz2', 'twoMs': 1},
                                            {'e': Rational(-10,1), 'function': 'f_z(x2-y2)', 'twoMs': -1},
                                            {
                                                'e': (Rational(5,1)*exp(2*pi*I*Rational(1,4))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1G3h',
                                'dim': 4,
                                'from': {'irrep': '1G3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(2,1), 'function': 'f_z3', 'twoMs': 1},
                                            {
                                                'e': (Rational(-3,1)*exp(2*pi*I*Rational(1,12)) + Rational(3,1)*exp(2*pi*I*Rational(3,12))),
                                                'function': 'f_yz2',
                                                'twoMs': -1
                                            },
                                            {'e': Rational(-6,1), 'function': 'f_z(x2-y2)', 'twoMs': 1},
                                            {
                                                'e': (Rational(4,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-2,1), 'function': 'f_z3', 'twoMs': -1},
                                            {
                                                'e': (Rational(3,1)*exp(2*pi*I*Rational(1,12)) + Rational(-3,1)*exp(2*pi*I*Rational(3,12))),
                                                'function': 'f_yz2',
                                                'twoMs': 1
                                            },
                                            {'e': Rational(6,1), 'function': 'f_z(x2-y2)', 'twoMs': -1},
                                            {
                                                'e': (Rational(4,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-2,1), 'function': 'f_z3', 'twoMs': -1},
                                            {'e': (Rational(-3,1)*exp(2*pi*I*Rational(1,12))), 'function': 'f_yz2', 'twoMs': 1},
                                            {'e': Rational(6,1), 'function': 'f_z(x2-y2)', 'twoMs': -1},
                                            {
                                                'e': (Rational(-4,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 3
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-2,1), 'function': 'f_z3', 'twoMs': 1},
                                            {
                                                'e': (Rational(-3,1)*exp(2*pi*I*Rational(1,12))),
                                                'function': 'f_yz2',
                                                'twoMs': -1
                                            },
                                            {'e': Rational(6,1), 'function': 'f_z(x2-y2)', 'twoMs': 1},
                                            {
                                                'e': (Rational(4,1) + Rational(4,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 4
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1G3h',
                                'dim': 4,
                                'from': {'irrep': '1G3hu', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(2,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'f_z3',
                                                'twoMs': 1
                                            },
                                            {'e': Rational(4,1), 'function': 'f_xz2', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'function': 'f_yz2', 'twoMs': -1},
                                            {
                                                'e': (Rational(10,1) + Rational(10,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-5,1)*exp(2*pi*I*Rational(1,12))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-2,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'f_z3',
                                                'twoMs': -1
                                            },
                                            {'e': Rational(4,1), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'function': 'f_yz2', 'twoMs': 1},
                                            {
                                                'e': (Rational(-10,1) + Rational(-10,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(5,1)*exp(2*pi*I*Rational(1,12))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'function': 'f_z3', 'twoMs': -1},
                                            {'e': Rational(4,1), 'function': 'f_xz2', 'twoMs': 1},
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                                'function': 'f_yz2',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(10,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-5,1)*exp(2*pi*I*Rational(1,12)) + Rational(5,1)*exp(2*pi*I*Rational(3,12))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 3
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'function': 'f_z3', 'twoMs': 1},
                                            {'e': Rational(-4,1), 'function': 'f_xz2', 'twoMs': -1},
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                                'function': 'f_yz2',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(10,1)*exp(2*pi*I*Rational(1,3))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-5,1)*exp(2*pi*I*Rational(1,12)) + Rational(5,1)*exp(2*pi*I*Rational(3,12))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 4
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'Tu'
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
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]}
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
                    'corepresentation': '1G3h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 3, 'terms': [{'e': Rational(1,1), 'i': 3}]},
                        {'mu': 4, 'terms': [{'e': Rational(1,1), 'i': 4}]}
                    ]
                }
            ],
            'irrep': '1G3hg',
            'terms': [{'corepresentation': '1G3h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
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
                    'corepresentation': '1G3h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 3, 'terms': [{'e': Rational(-1,1), 'i': 3}]},
                        {'mu': 4, 'terms': [{'e': Rational(-1,1), 'i': 4}]}
                    ]
                }
            ],
            'irrep': '1G3hu',
            'terms': [{'corepresentation': '1G3h', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 44,
            'blocks': [
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': -3},
                                {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 1}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -1},
                                {'e': Rational(-1,1), 'twoM': 3}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -1},
                                {'e': Rational(-1,1), 'twoM': 3}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'twoM': -3},
                                {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 1}
                            ],
                            'mu': 4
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
                            'components': [{'e': Rational(5,1), 'twoM': -3}, {'e': Rational(-1,1), 'twoM': 5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': Rational(-1,1), 'twoM': -5}, {'e': Rational(5,1), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': -3},
                                {'e': (Rational(-2,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 1},
                                {'e': Rational(1,1), 'twoM': 5}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': -5},
                                {'e': (Rational(-2,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -1},
                                {'e': Rational(1,1), 'twoM': 3}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': -5},
                                {'e': (Rational(2,1) + Rational(4,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -1},
                                {'e': Rational(1,1), 'twoM': 3}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'twoM': -3},
                                {'e': (Rational(-2,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 1},
                                {'e': Rational(-1,1), 'twoM': 5}
                            ],
                            'mu': 4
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
                            'components': [{'e': Rational(1,1), 'twoM': -7}, {'e': Rational(7,1), 'twoM': 1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': Rational(-7,1), 'twoM': -1}, {'e': Rational(-1,1), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'twoM': -3}, {'e': Rational(-1,1), 'twoM': 5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': Rational(1,1), 'twoM': -5}, {'e': Rational(-1,1), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': -7},
                                {'e': (Rational(3,1) + Rational(6,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -3},
                                {'e': Rational(-5,1), 'twoM': 1},
                                {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 5}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -5},
                                {'e': Rational(5,1), 'twoM': -1},
                                {'e': (Rational(-3,1) + Rational(-6,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 3},
                                {'e': Rational(-1,1), 'twoM': 7}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -5},
                                {'e': Rational(5,1), 'twoM': -1},
                                {'e': (Rational(3,1) + Rational(6,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 3},
                                {'e': Rational(-1,1), 'twoM': 7}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'twoM': -7},
                                {'e': (Rational(3,1) + Rational(6,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -3},
                                {'e': Rational(5,1), 'twoM': 1},
                                {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 5}
                            ],
                            'mu': 4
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
                            'components': [
                                {'e': Rational(1,1), 'twoM': -7},
                                {'e': Rational(14,1), 'twoM': 1},
                                {'e': Rational(1,1), 'twoM': 9}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': -9},
                                {'e': Rational(14,1), 'twoM': -1},
                                {'e': Rational(1,1), 'twoM': 7}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(5,1), 'twoM': -7},
                                {'e': Rational(-14,1), 'twoM': 1},
                                {'e': (Rational(8,1) + Rational(16,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 5},
                                {'e': Rational(1,1), 'twoM': 9}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': -9},
                                {'e': (Rational(8,1) + Rational(16,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -5},
                                {'e': Rational(-14,1), 'twoM': -1},
                                {'e': Rational(5,1), 'twoM': 7}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': -9},
                                {'e': (Rational(-8,1) + Rational(-16,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -5},
                                {'e': Rational(-14,1), 'twoM': -1},
                                {'e': Rational(5,1), 'twoM': 7}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': Rational(-5,1), 'twoM': -7},
                                {'e': Rational(14,1), 'twoM': 1},
                                {'e': (Rational(8,1) + Rational(16,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 5},
                                {'e': Rational(-1,1), 'twoM': 9}
                            ],
                            'mu': 4
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(3,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -7},
                                {
                                    'e': (Rational(16,1)*exp(2*pi*I*Rational(1,12)) + Rational(-8,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -3
                                },
                                {'e': (Rational(6,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 9}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9},
                                {'e': (Rational(6,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -1},
                                {
                                    'e': (Rational(16,1)*exp(2*pi*I*Rational(1,12)) + Rational(-8,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 3
                                },
                                {'e': (Rational(3,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 7}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9},
                                {'e': (Rational(-6,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -1},
                                {
                                    'e': (Rational(16,1)*exp(2*pi*I*Rational(1,12)) + Rational(-8,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 3
                                },
                                {'e': (Rational(-3,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 7}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': (Rational(3,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -7},
                                {
                                    'e': (Rational(-16,1)*exp(2*pi*I*Rational(1,12)) + Rational(8,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -3
                                },
                                {'e': (Rational(6,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 9}
                            ],
                            'mu': 4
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
                            'components': [
                                {'e': Rational(1,1), 'twoM': -11},
                                {'e': Rational(-22,1), 'twoM': -3},
                                {'e': Rational(-11,1), 'twoM': 5}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(11,1), 'twoM': -5},
                                {'e': Rational(22,1), 'twoM': 3},
                                {'e': Rational(-1,1), 'twoM': 11}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(5,1), 'twoM': -7},
                                {'e': Rational(-6,1), 'twoM': 1},
                                {'e': Rational(1,1), 'twoM': 9}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'twoM': -9},
                                {'e': Rational(6,1), 'twoM': -1},
                                {'e': Rational(-5,1), 'twoM': 7}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': -11},
                                {'e': Rational(20,1), 'twoM': -3},
                                {'e': (Rational(-14,1) + Rational(-28,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 1},
                                {'e': Rational(-5,1), 'twoM': 5},
                                {'e': (Rational(-2,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 9}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(2,1) + Rational(4,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -9},
                                {'e': Rational(5,1), 'twoM': -5},
                                {'e': (Rational(14,1) + Rational(28,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -1},
                                {'e': Rational(-20,1), 'twoM': 3},
                                {'e': Rational(-1,1), 'twoM': 11}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': (Rational(-2,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -9},
                                {'e': Rational(5,1), 'twoM': -5},
                                {'e': (Rational(-14,1) + Rational(-28,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -1},
                                {'e': Rational(-20,1), 'twoM': 3},
                                {'e': Rational(-1,1), 'twoM': 11}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'twoM': -11},
                                {'e': Rational(-20,1), 'twoM': -3},
                                {'e': (Rational(-14,1) + Rational(-28,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 1},
                                {'e': Rational(5,1), 'twoM': 5},
                                {'e': (Rational(-2,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 9}
                            ],
                            'mu': 4
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -11},
                                {'e': Rational(13,1), 'twoM': -7},
                                {'e': (Rational(-6,1) + Rational(-12,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -3},
                                {'e': Rational(42,1), 'twoM': 1},
                                {'e': (Rational(21,1) + Rational(42,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 5},
                                {'e': Rational(-7,1), 'twoM': 9}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(7,1), 'twoM': -9},
                                {'e': (Rational(-21,1) + Rational(-42,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -5},
                                {'e': Rational(-42,1), 'twoM': -1},
                                {'e': (Rational(6,1) + Rational(12,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 3},
                                {'e': Rational(-13,1), 'twoM': 7},
                                {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 11}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(7,1), 'twoM': -9},
                                {'e': (Rational(21,1) + Rational(42,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -5},
                                {'e': Rational(-42,1), 'twoM': -1},
                                {'e': (Rational(-6,1) + Rational(-12,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 3},
                                {'e': Rational(-13,1), 'twoM': 7},
                                {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 11}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -11},
                                {'e': Rational(-13,1), 'twoM': -7},
                                {'e': (Rational(-6,1) + Rational(-12,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -3},
                                {'e': Rational(-42,1), 'twoM': 1},
                                {'e': (Rational(21,1) + Rational(42,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 5},
                                {'e': Rational(7,1), 'twoM': 9}
                            ],
                            'mu': 4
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
                            'components': [
                                {'e': Rational(13,1), 'twoM': -11},
                                {'e': Rational(-143,1), 'twoM': 5},
                                {'e': Rational(2,1), 'twoM': 13}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(2,1), 'twoM': -13},
                                {'e': Rational(-143,1), 'twoM': -5},
                                {'e': Rational(13,1), 'twoM': 11}
                            ],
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
                            'components': [
                                {'e': Rational(1,1), 'twoM': -7},
                                {'e': Rational(-2,1), 'twoM': 1},
                                {'e': Rational(1,1), 'twoM': 9}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': -9},
                                {'e': Rational(-2,1), 'twoM': -1},
                                {'e': Rational(1,1), 'twoM': 7}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(3,1), 'twoM': -11},
                                {'e': Rational(57,1), 'twoM': -3},
                                {'e': Rational(5,1), 'twoM': 5},
                                {'e': Rational(-1,1), 'twoM': 13}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'twoM': -13},
                                {'e': Rational(5,1), 'twoM': -5},
                                {'e': Rational(57,1), 'twoM': 3},
                                {'e': Rational(3,1), 'twoM': 11}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(5,1), 'twoM': -11},
                                {'e': Rational(33,1), 'twoM': -3},
                                {'e': (Rational(-88,1) + Rational(-176,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 1},
                                {'e': Rational(55,1), 'twoM': 5},
                                {'e': (Rational(-8,1) + Rational(-16,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 9},
                                {'e': Rational(3,1), 'twoM': 13}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(3,1), 'twoM': -13},
                                {'e': (Rational(-8,1) + Rational(-16,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -9},
                                {'e': Rational(55,1), 'twoM': -5},
                                {'e': (Rational(-88,1) + Rational(-176,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -1},
                                {'e': Rational(33,1), 'twoM': 3},
                                {'e': Rational(5,1), 'twoM': 11}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(3,1), 'twoM': -13},
                                {'e': (Rational(8,1) + Rational(16,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -9},
                                {'e': Rational(55,1), 'twoM': -5},
                                {'e': (Rational(88,1) + Rational(176,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -1},
                                {'e': Rational(33,1), 'twoM': 3},
                                {'e': Rational(5,1), 'twoM': 11}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': Rational(-5,1), 'twoM': -11},
                                {'e': Rational(-33,1), 'twoM': -3},
                                {'e': (Rational(-88,1) + Rational(-176,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 1},
                                {'e': Rational(-55,1), 'twoM': 5},
                                {'e': (Rational(-8,1) + Rational(-16,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 9},
                                {'e': Rational(-3,1), 'twoM': 13}
                            ],
                            'mu': 4
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(7,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -11},
                                {
                                    'e': (Rational(-52,1)*exp(2*pi*I*Rational(1,12)) + Rational(26,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -7
                                },
                                {'e': (Rational(-63,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3},
                                {
                                    'e': (Rational(-24,1)*exp(2*pi*I*Rational(1,12)) + Rational(12,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 1
                                },
                                {'e': (Rational(25,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 5},
                                {
                                    'e': (Rational(12,1)*exp(2*pi*I*Rational(1,12)) + Rational(-6,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 9
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 13}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -13},
                                {
                                    'e': (Rational(12,1)*exp(2*pi*I*Rational(1,12)) + Rational(-6,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -9
                                },
                                {'e': (Rational(25,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5},
                                {
                                    'e': (Rational(-24,1)*exp(2*pi*I*Rational(1,12)) + Rational(12,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -1
                                },
                                {'e': (Rational(-63,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3},
                                {
                                    'e': (Rational(-52,1)*exp(2*pi*I*Rational(1,12)) + Rational(26,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 7
                                },
                                {'e': (Rational(7,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 11}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -13},
                                {
                                    'e': (Rational(12,1)*exp(2*pi*I*Rational(1,12)) + Rational(-6,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -9
                                },
                                {'e': (Rational(-25,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5},
                                {
                                    'e': (Rational(-24,1)*exp(2*pi*I*Rational(1,12)) + Rational(12,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -1
                                },
                                {'e': (Rational(63,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3},
                                {
                                    'e': (Rational(-52,1)*exp(2*pi*I*Rational(1,12)) + Rational(26,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 7
                                },
                                {'e': (Rational(-7,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 11}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': (Rational(7,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -11},
                                {
                                    'e': (Rational(52,1)*exp(2*pi*I*Rational(1,12)) + Rational(-26,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -7
                                },
                                {'e': (Rational(-63,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3},
                                {
                                    'e': (Rational(24,1)*exp(2*pi*I*Rational(1,12)) + Rational(-12,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 1
                                },
                                {'e': (Rational(25,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 5},
                                {
                                    'e': (Rational(-12,1)*exp(2*pi*I*Rational(1,12)) + Rational(6,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 9
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 13}
                            ],
                            'mu': 4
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
                            'components': [
                                {'e': Rational(1,1), 'twoM': -15},
                                {'e': Rational(21,1), 'twoM': -7},
                                {'e': Rational(99,1), 'twoM': 1},
                                {'e': Rational(7,1), 'twoM': 9}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-7,1), 'twoM': -9},
                                {'e': Rational(-99,1), 'twoM': -1},
                                {'e': Rational(-21,1), 'twoM': 7},
                                {'e': Rational(-1,1), 'twoM': 15}
                            ],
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
                            'components': [
                                {'e': Rational(1,1), 'twoM': -11},
                                {'e': Rational(13,1), 'twoM': -3},
                                {'e': Rational(-13,1), 'twoM': 5},
                                {'e': Rational(-1,1), 'twoM': 13}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': -13},
                                {'e': Rational(13,1), 'twoM': -5},
                                {'e': Rational(-13,1), 'twoM': 3},
                                {'e': Rational(-1,1), 'twoM': 11}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': -15},
                                {'e': (Rational(49,1) + Rational(98,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -3},
                                {'e': Rational(-51,1), 'twoM': 1},
                                {'e': (Rational(14,1) + Rational(28,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 5},
                                {'e': Rational(-14,1), 'twoM': 9},
                                {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 13}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -13},
                                {'e': Rational(14,1), 'twoM': -9},
                                {'e': (Rational(-14,1) + Rational(-28,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -5},
                                {'e': Rational(51,1), 'twoM': -1},
                                {'e': (Rational(-49,1) + Rational(-98,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 3},
                                {'e': Rational(-1,1), 'twoM': 15}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -13},
                                {'e': Rational(14,1), 'twoM': -9},
                                {'e': (Rational(14,1) + Rational(28,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -5},
                                {'e': Rational(51,1), 'twoM': -1},
                                {'e': (Rational(49,1) + Rational(98,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 3},
                                {'e': Rational(-1,1), 'twoM': 15}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'twoM': -15},
                                {'e': (Rational(49,1) + Rational(98,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -3},
                                {'e': Rational(51,1), 'twoM': 1},
                                {'e': (Rational(14,1) + Rational(28,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 5},
                                {'e': Rational(14,1), 'twoM': 9},
                                {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 13}
                            ],
                            'mu': 4
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(49,1) + Rational(98,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -15},
                                {'e': Rational(-2460,1), 'twoM': -11},
                                {'e': Rational(2145,1), 'twoM': -3},
                                {
                                    'e': (Rational(-6435,1) + Rational(-12870,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 1
                                },
                                {'e': Rational(-9438,1), 'twoM': 5},
                                {'e': (Rational(3250,1) + Rational(6500,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 9},
                                {'e': Rational(345,1), 'twoM': 13}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-345,1), 'twoM': -13},
                                {
                                    'e': (Rational(-3250,1) + Rational(-6500,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -9
                                },
                                {'e': Rational(9438,1), 'twoM': -5},
                                {
                                    'e': (Rational(6435,1) + Rational(12870,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -1
                                },
                                {'e': Rational(-2145,1), 'twoM': 3},
                                {'e': Rational(2460,1), 'twoM': 11},
                                {'e': (Rational(-49,1) + Rational(-98,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 15}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(-345,1), 'twoM': -13},
                                {
                                    'e': (Rational(3250,1) + Rational(6500,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -9
                                },
                                {'e': Rational(9438,1), 'twoM': -5},
                                {
                                    'e': (Rational(-6435,1) + Rational(-12870,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -1
                                },
                                {'e': Rational(-2145,1), 'twoM': 3},
                                {'e': Rational(2460,1), 'twoM': 11},
                                {'e': (Rational(49,1) + Rational(98,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 15}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': (Rational(49,1) + Rational(98,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -15},
                                {'e': Rational(2460,1), 'twoM': -11},
                                {'e': Rational(-2145,1), 'twoM': -3},
                                {
                                    'e': (Rational(-6435,1) + Rational(-12870,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 1
                                },
                                {'e': Rational(9438,1), 'twoM': 5},
                                {'e': (Rational(3250,1) + Rational(6500,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 9},
                                {'e': Rational(-345,1), 'twoM': 13}
                            ],
                            'mu': 4
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': -15},
                                {'e': (Rational(-17,1) + Rational(-34,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -11},
                                {'e': Rational(-171,1), 'twoM': -7},
                                {'e': (Rational(11,1) + Rational(22,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -3},
                                {'e': Rational(99,1), 'twoM': 1},
                                {'e': (Rational(77,1) + Rational(154,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 5},
                                {'e': Rational(7,1), 'twoM': 9},
                                {'e': (Rational(-7,1) + Rational(-14,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 13}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(7,1) + Rational(14,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -13},
                                {'e': Rational(-7,1), 'twoM': -9},
                                {'e': (Rational(-77,1) + Rational(-154,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -5},
                                {'e': Rational(-99,1), 'twoM': -1},
                                {'e': (Rational(-11,1) + Rational(-22,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 3},
                                {'e': Rational(171,1), 'twoM': 7},
                                {'e': (Rational(17,1) + Rational(34,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 11},
                                {'e': Rational(-1,1), 'twoM': 15}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': (Rational(-7,1) + Rational(-14,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -13},
                                {'e': Rational(-7,1), 'twoM': -9},
                                {'e': (Rational(77,1) + Rational(154,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -5},
                                {'e': Rational(-99,1), 'twoM': -1},
                                {'e': (Rational(11,1) + Rational(22,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 3},
                                {'e': Rational(171,1), 'twoM': 7},
                                {'e': (Rational(-17,1) + Rational(-34,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 11},
                                {'e': Rational(-1,1), 'twoM': 15}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'twoM': -15},
                                {'e': (Rational(-17,1) + Rational(-34,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -11},
                                {'e': Rational(171,1), 'twoM': -7},
                                {'e': (Rational(11,1) + Rational(22,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -3},
                                {'e': Rational(-99,1), 'twoM': 1},
                                {'e': (Rational(77,1) + Rational(154,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 5},
                                {'e': Rational(-7,1), 'twoM': 9},
                                {'e': (Rational(-7,1) + Rational(-14,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 13}
                            ],
                            'mu': 4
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
                            'components': [
                                {'e': Rational(51,1), 'twoM': -15},
                                {'e': Rational(4862,1), 'twoM': 1},
                                {'e': Rational(952,1), 'twoM': 9},
                                {'e': Rational(23,1), 'twoM': 17}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(23,1), 'twoM': -17},
                                {'e': Rational(952,1), 'twoM': -9},
                                {'e': Rational(4862,1), 'twoM': -1},
                                {'e': Rational(51,1), 'twoM': 15}
                            ],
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
                            'components': [
                                {'e': Rational(5,1), 'twoM': -11},
                                {'e': Rational(-11,1), 'twoM': -3},
                                {'e': Rational(7,1), 'twoM': 5},
                                {'e': Rational(-1,1), 'twoM': 13}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'twoM': -13},
                                {'e': Rational(7,1), 'twoM': -5},
                                {'e': Rational(-11,1), 'twoM': 3},
                                {'e': Rational(5,1), 'twoM': 11}
                            ],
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
                            'components': [
                                {'e': Rational(7,1), 'twoM': -15},
                                {'e': Rational(-212,1), 'twoM': -7},
                                {'e': Rational(-110,1), 'twoM': 1},
                                {'e': Rational(60,1), 'twoM': 9},
                                {'e': Rational(-1,1), 'twoM': 17}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'twoM': -17},
                                {'e': Rational(60,1), 'twoM': -9},
                                {'e': Rational(-110,1), 'twoM': -1},
                                {'e': Rational(-212,1), 'twoM': 7},
                                {'e': Rational(7,1), 'twoM': 15}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(39,1), 'twoM': -15},
                                {'e': (Rational(936,1) + Rational(1872,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -3},
                                {'e': Rational(-2210,1), 'twoM': 1},
                                {'e': (Rational(1456,1) + Rational(2912,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 5},
                                {'e': Rational(-280,1), 'twoM': 9},
                                {'e': (Rational(40,1) + Rational(80,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 13},
                                {'e': Rational(19,1), 'twoM': 17}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(19,1), 'twoM': -17},
                                {'e': (Rational(40,1) + Rational(80,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -13},
                                {'e': Rational(-280,1), 'twoM': -9},
                                {
                                    'e': (Rational(1456,1) + Rational(2912,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -5
                                },
                                {'e': Rational(-2210,1), 'twoM': -1},
                                {'e': (Rational(936,1) + Rational(1872,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 3},
                                {'e': Rational(39,1), 'twoM': 15}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(19,1), 'twoM': -17},
                                {'e': (Rational(-40,1) + Rational(-80,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -13},
                                {'e': Rational(-280,1), 'twoM': -9},
                                {
                                    'e': (Rational(-1456,1) + Rational(-2912,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -5
                                },
                                {'e': Rational(-2210,1), 'twoM': -1},
                                {
                                    'e': (Rational(-936,1) + Rational(-1872,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 3
                                },
                                {'e': Rational(39,1), 'twoM': 15}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': Rational(-39,1), 'twoM': -15},
                                {'e': (Rational(936,1) + Rational(1872,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -3},
                                {'e': Rational(2210,1), 'twoM': 1},
                                {'e': (Rational(1456,1) + Rational(2912,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 5},
                                {'e': Rational(280,1), 'twoM': 9},
                                {'e': (Rational(40,1) + Rational(80,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 13},
                                {'e': Rational(-19,1), 'twoM': 17}
                            ],
                            'mu': 4
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(11,1) + Rational(22,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -15},
                                {'e': Rational(124,1), 'twoM': -11},
                                {'e': Rational(572,1), 'twoM': -3},
                                {'e': (Rational(286,1) + Rational(572,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 1},
                                {'e': Rational(-364,1), 'twoM': 5},
                                {'e': (Rational(-168,1) + Rational(-336,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 9},
                                {'e': Rational(52,1), 'twoM': 13},
                                {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 17}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -17},
                                {'e': Rational(52,1), 'twoM': -13},
                                {
                                    'e': (Rational(-168,1) + Rational(-336,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -9
                                },
                                {'e': Rational(-364,1), 'twoM': -5},
                                {'e': (Rational(286,1) + Rational(572,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -1},
                                {'e': Rational(572,1), 'twoM': 3},
                                {'e': Rational(124,1), 'twoM': 11},
                                {'e': (Rational(11,1) + Rational(22,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 15}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -17},
                                {'e': Rational(52,1), 'twoM': -13},
                                {'e': (Rational(168,1) + Rational(336,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -9},
                                {'e': Rational(-364,1), 'twoM': -5},
                                {
                                    'e': (Rational(-286,1) + Rational(-572,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -1
                                },
                                {'e': Rational(572,1), 'twoM': 3},
                                {'e': Rational(124,1), 'twoM': 11},
                                {'e': (Rational(-11,1) + Rational(-22,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 15}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': (Rational(11,1) + Rational(22,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -15},
                                {'e': Rational(-124,1), 'twoM': -11},
                                {'e': Rational(-572,1), 'twoM': -3},
                                {'e': (Rational(286,1) + Rational(572,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 1},
                                {'e': Rational(364,1), 'twoM': 5},
                                {'e': (Rational(-168,1) + Rational(-336,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 9},
                                {'e': Rational(-52,1), 'twoM': 13},
                                {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 17}
                            ],
                            'mu': 4
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(7,1), 'twoM': -15},
                                {'e': Rational(172,1), 'twoM': -7},
                                {
                                    'e': (Rational(-176,1) + Rational(-352,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -3
                                },
                                {'e': Rational(-110,1), 'twoM': 1},
                                {'e': (Rational(32,1) + Rational(64,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 5},
                                {'e': Rational(60,1), 'twoM': 9},
                                {'e': (Rational(16,1) + Rational(32,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 13},
                                {'e': Rational(-1,1), 'twoM': 17}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'twoM': -17},
                                {'e': (Rational(16,1) + Rational(32,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -13},
                                {'e': Rational(60,1), 'twoM': -9},
                                {'e': (Rational(32,1) + Rational(64,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -5},
                                {'e': Rational(-110,1), 'twoM': -1},
                                {'e': (Rational(-176,1) + Rational(-352,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 3},
                                {'e': Rational(172,1), 'twoM': 7},
                                {'e': Rational(7,1), 'twoM': 15}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'twoM': -17},
                                {'e': (Rational(-16,1) + Rational(-32,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -13},
                                {'e': Rational(60,1), 'twoM': -9},
                                {'e': (Rational(-32,1) + Rational(-64,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -5},
                                {'e': Rational(-110,1), 'twoM': -1},
                                {'e': (Rational(176,1) + Rational(352,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 3},
                                {'e': Rational(172,1), 'twoM': 7},
                                {'e': Rational(7,1), 'twoM': 15}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': Rational(-7,1), 'twoM': -15},
                                {'e': Rational(-172,1), 'twoM': -7},
                                {
                                    'e': (Rational(-176,1) + Rational(-352,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -3
                                },
                                {'e': Rational(110,1), 'twoM': 1},
                                {'e': (Rational(32,1) + Rational(64,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 5},
                                {'e': Rational(-60,1), 'twoM': 9},
                                {'e': (Rational(16,1) + Rational(32,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 13},
                                {'e': Rational(1,1), 'twoM': 17}
                            ],
                            'mu': 4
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
                            'components': [
                                {'e': Rational(1,1), 'twoM': -19},
                                {'e': Rational(-342,1), 'twoM': -3},
                                {'e': Rational(-152,1), 'twoM': 5},
                                {'e': Rational(-19,1), 'twoM': 13}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(19,1), 'twoM': -13},
                                {'e': Rational(152,1), 'twoM': -5},
                                {'e': Rational(342,1), 'twoM': 3},
                                {'e': Rational(-1,1), 'twoM': 19}
                            ],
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
                            'components': [
                                {'e': Rational(39,1), 'twoM': -15},
                                {'e': Rational(-442,1), 'twoM': 1},
                                {'e': Rational(408,1), 'twoM': 9},
                                {'e': Rational(-5,1), 'twoM': 17}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(5,1), 'twoM': -17},
                                {'e': Rational(-408,1), 'twoM': -9},
                                {'e': Rational(442,1), 'twoM': -1},
                                {'e': Rational(-39,1), 'twoM': 15}
                            ],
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
                            'components': [
                                {'e': Rational(1,1), 'twoM': -19},
                                {'e': Rational(-140,1), 'twoM': -11},
                                {'e': Rational(78,1), 'twoM': -3},
                                {'e': Rational(-572,1), 'twoM': 5},
                                {'e': Rational(121,1), 'twoM': 13}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-121,1), 'twoM': -13},
                                {'e': Rational(572,1), 'twoM': -5},
                                {'e': Rational(-78,1), 'twoM': 3},
                                {'e': Rational(140,1), 'twoM': 11},
                                {'e': Rational(-1,1), 'twoM': 19}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(15,1), 'twoM': -15},
                                {'e': Rational(348,1), 'twoM': -7},
                                {'e': Rational(-286,1), 'twoM': 1},
                                {'e': Rational(-84,1), 'twoM': 9},
                                {'e': Rational(7,1), 'twoM': 17}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-7,1), 'twoM': -17},
                                {'e': Rational(84,1), 'twoM': -9},
                                {'e': Rational(286,1), 'twoM': -1},
                                {'e': Rational(-348,1), 'twoM': 7},
                                {'e': Rational(-15,1), 'twoM': 15}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(10,1)*exp(2*pi*I*Rational(1,12)) + Rational(-5,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -19
                                },
                                {'e': (Rational(-924,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -7},
                                {
                                    'e': (Rational(1332,1)*exp(2*pi*I*Rational(1,12)) + Rational(-666,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -3
                                },
                                {'e': (Rational(-2596,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 1},
                                {
                                    'e': (Rational(1200,1)*exp(2*pi*I*Rational(1,12)) + Rational(-600,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 5
                                },
                                {'e': (Rational(-324,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 9},
                                {
                                    'e': (Rational(18,1)*exp(2*pi*I*Rational(1,12)) + Rational(-9,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 13
                                },
                                {'e': (Rational(4,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 17}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-4,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -17},
                                {
                                    'e': (Rational(-18,1)*exp(2*pi*I*Rational(1,12)) + Rational(9,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -13
                                },
                                {'e': (Rational(324,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9},
                                {
                                    'e': (Rational(-1200,1)*exp(2*pi*I*Rational(1,12)) + Rational(600,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -5
                                },
                                {'e': (Rational(2596,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -1},
                                {
                                    'e': (Rational(-1332,1)*exp(2*pi*I*Rational(1,12)) + Rational(666,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 3
                                },
                                {'e': (Rational(924,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 7},
                                {
                                    'e': (Rational(-10,1)*exp(2*pi*I*Rational(1,12)) + Rational(5,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 19
                                }
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': (Rational(4,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -17},
                                {
                                    'e': (Rational(-18,1)*exp(2*pi*I*Rational(1,12)) + Rational(9,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -13
                                },
                                {'e': (Rational(-324,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -9},
                                {
                                    'e': (Rational(-1200,1)*exp(2*pi*I*Rational(1,12)) + Rational(600,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -5
                                },
                                {'e': (Rational(-2596,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -1},
                                {
                                    'e': (Rational(-1332,1)*exp(2*pi*I*Rational(1,12)) + Rational(666,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 3
                                },
                                {'e': (Rational(-924,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 7},
                                {
                                    'e': (Rational(-10,1)*exp(2*pi*I*Rational(1,12)) + Rational(5,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 19
                                }
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-10,1)*exp(2*pi*I*Rational(1,12)) + Rational(5,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -19
                                },
                                {'e': (Rational(-924,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -7},
                                {
                                    'e': (Rational(-1332,1)*exp(2*pi*I*Rational(1,12)) + Rational(666,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -3
                                },
                                {'e': (Rational(-2596,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 1},
                                {
                                    'e': (Rational(-1200,1)*exp(2*pi*I*Rational(1,12)) + Rational(600,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 5
                                },
                                {'e': (Rational(-324,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 9},
                                {
                                    'e': (Rational(-18,1)*exp(2*pi*I*Rational(1,12)) + Rational(9,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 13
                                },
                                {'e': (Rational(4,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 17}
                            ],
                            'mu': 4
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(33,1) + Rational(66,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -19},
                                {'e': Rational(-4999,1), 'twoM': -15},
                                {'e': Rational(-21896,1), 'twoM': -7},
                                {
                                    'e': (Rational(92378,1) + Rational(184756,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -3
                                },
                                {'e': Rational(-4862,1), 'twoM': 1},
                                {
                                    'e': (Rational(-76024,1) + Rational(-152048,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 5
                                },
                                {'e': Rational(54128,1), 'twoM': 9},
                                {
                                    'e': (Rational(-7939,1) + Rational(-15878,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 13
                                },
                                {'e': Rational(2973,1), 'twoM': 17}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-2973,1), 'twoM': -17},
                                {
                                    'e': (Rational(7939,1) + Rational(15878,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -13
                                },
                                {'e': Rational(-54128,1), 'twoM': -9},
                                {
                                    'e': (Rational(76024,1) + Rational(152048,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -5
                                },
                                {'e': Rational(4862,1), 'twoM': -1},
                                {
                                    'e': (Rational(-92378,1) + Rational(-184756,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 3
                                },
                                {'e': Rational(21896,1), 'twoM': 7},
                                {'e': Rational(4999,1), 'twoM': 15},
                                {'e': (Rational(-33,1) + Rational(-66,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 19}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(-2973,1), 'twoM': -17},
                                {
                                    'e': (Rational(-7939,1) + Rational(-15878,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -13
                                },
                                {'e': Rational(-54128,1), 'twoM': -9},
                                {
                                    'e': (Rational(-76024,1) + Rational(-152048,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -5
                                },
                                {'e': Rational(4862,1), 'twoM': -1},
                                {
                                    'e': (Rational(92378,1) + Rational(184756,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 3
                                },
                                {'e': Rational(21896,1), 'twoM': 7},
                                {'e': Rational(4999,1), 'twoM': 15},
                                {'e': (Rational(33,1) + Rational(66,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 19}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': (Rational(33,1) + Rational(66,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -19},
                                {'e': Rational(4999,1), 'twoM': -15},
                                {'e': Rational(21896,1), 'twoM': -7},
                                {
                                    'e': (Rational(92378,1) + Rational(184756,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -3
                                },
                                {'e': Rational(4862,1), 'twoM': 1},
                                {
                                    'e': (Rational(-76024,1) + Rational(-152048,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 5
                                },
                                {'e': Rational(-54128,1), 'twoM': 9},
                                {
                                    'e': (Rational(-7939,1) + Rational(-15878,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 13
                                },
                                {'e': Rational(-2973,1), 'twoM': 17}
                            ],
                            'mu': 4
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': -19},
                                {
                                    'e': (Rational(-51,1) + Rational(-102,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -15
                                },
                                {'e': Rational(628,1), 'twoM': -11},
                                {'e': (Rational(532,1) + Rational(1064,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -7},
                                {'e': Rational(78,1), 'twoM': -3},
                                {
                                    'e': (Rational(-858,1) + Rational(-1716,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 1
                                },
                                {'e': Rational(-572,1), 'twoM': 5},
                                {'e': (Rational(132,1) + Rational(264,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 9},
                                {'e': Rational(121,1), 'twoM': 13},
                                {'e': (Rational(-11,1) + Rational(-22,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 17}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(11,1) + Rational(22,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -17},
                                {'e': Rational(-121,1), 'twoM': -13},
                                {
                                    'e': (Rational(-132,1) + Rational(-264,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -9
                                },
                                {'e': Rational(572,1), 'twoM': -5},
                                {'e': (Rational(858,1) + Rational(1716,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -1},
                                {'e': Rational(-78,1), 'twoM': 3},
                                {
                                    'e': (Rational(-532,1) + Rational(-1064,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 7
                                },
                                {'e': Rational(-628,1), 'twoM': 11},
                                {'e': (Rational(51,1) + Rational(102,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 15},
                                {'e': Rational(-1,1), 'twoM': 19}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': (Rational(-11,1) + Rational(-22,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -17},
                                {'e': Rational(-121,1), 'twoM': -13},
                                {'e': (Rational(132,1) + Rational(264,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -9},
                                {'e': Rational(572,1), 'twoM': -5},
                                {
                                    'e': (Rational(-858,1) + Rational(-1716,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -1
                                },
                                {'e': Rational(-78,1), 'twoM': 3},
                                {'e': (Rational(532,1) + Rational(1064,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 7},
                                {'e': Rational(-628,1), 'twoM': 11},
                                {'e': (Rational(-51,1) + Rational(-102,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 15},
                                {'e': Rational(-1,1), 'twoM': 19}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'twoM': -19},
                                {
                                    'e': (Rational(-51,1) + Rational(-102,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -15
                                },
                                {'e': Rational(-628,1), 'twoM': -11},
                                {'e': (Rational(532,1) + Rational(1064,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -7},
                                {'e': Rational(-78,1), 'twoM': -3},
                                {
                                    'e': (Rational(-858,1) + Rational(-1716,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 1
                                },
                                {'e': Rational(572,1), 'twoM': 5},
                                {'e': (Rational(132,1) + Rational(264,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 9},
                                {'e': Rational(-121,1), 'twoM': 13},
                                {'e': (Rational(-11,1) + Rational(-22,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 17}
                            ],
                            'mu': 4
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
                            'components': [
                                {'e': Rational(39,1), 'twoM': -19},
                                {'e': Rational(-8398,1), 'twoM': -3},
                                {'e': Rational(-11628,1), 'twoM': 5},
                                {'e': Rational(-513,1), 'twoM': 13},
                                {'e': Rational(20,1), 'twoM': 21}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(20,1), 'twoM': -21},
                                {'e': Rational(-513,1), 'twoM': -13},
                                {'e': Rational(-11628,1), 'twoM': -5},
                                {'e': Rational(-8398,1), 'twoM': 3},
                                {'e': Rational(39,1), 'twoM': 19}
                            ],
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
                            'components': [
                                {'e': Rational(1,1), 'twoM': -15},
                                {'e': Rational(12,1), 'twoM': -7},
                                {'e': Rational(-26,1), 'twoM': 1},
                                {'e': Rational(12,1), 'twoM': 9},
                                {'e': Rational(1,1), 'twoM': 17}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'twoM': -17},
                                {'e': Rational(12,1), 'twoM': -9},
                                {'e': Rational(-26,1), 'twoM': -1},
                                {'e': Rational(12,1), 'twoM': 7},
                                {'e': Rational(1,1), 'twoM': 15}
                            ],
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
                            'components': [
                                {'e': Rational(11,1), 'twoM': -19},
                                {'e': Rational(259,1), 'twoM': -11},
                                {'e': Rational(1430,1), 'twoM': -3},
                                {'e': Rational(-610,1), 'twoM': 5},
                                {'e': Rational(-65,1), 'twoM': 13},
                                {'e': Rational(-1,1), 'twoM': 21}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'twoM': -21},
                                {'e': Rational(-65,1), 'twoM': -13},
                                {'e': Rational(-610,1), 'twoM': -5},
                                {'e': Rational(1430,1), 'twoM': 3},
                                {'e': Rational(259,1), 'twoM': 11},
                                {'e': Rational(11,1), 'twoM': 19}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(663,1), 'twoM': -19},
                                {'e': Rational(41990,1), 'twoM': -3},
                                {
                                    'e': (Rational(-100776,1) + Rational(-201552,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 1
                                },
                                {'e': Rational(77520,1), 'twoM': 5},
                                {
                                    'e': (Rational(-25840,1) + Rational(-51680,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 9
                                },
                                {'e': Rational(6555,1), 'twoM': 13},
                                {
                                    'e': (Rational(-360,1) + Rational(-720,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 17
                                },
                                {'e': Rational(248,1), 'twoM': 21}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(248,1), 'twoM': -21},
                                {
                                    'e': (Rational(-360,1) + Rational(-720,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -17
                                },
                                {'e': Rational(6555,1), 'twoM': -13},
                                {
                                    'e': (Rational(-25840,1) + Rational(-51680,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -9
                                },
                                {'e': Rational(77520,1), 'twoM': -5},
                                {
                                    'e': (Rational(-100776,1) + Rational(-201552,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -1
                                },
                                {'e': Rational(41990,1), 'twoM': 3},
                                {'e': Rational(663,1), 'twoM': 19}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(248,1), 'twoM': -21},
                                {'e': (Rational(360,1) + Rational(720,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -17},
                                {'e': Rational(6555,1), 'twoM': -13},
                                {
                                    'e': (Rational(25840,1) + Rational(51680,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -9
                                },
                                {'e': Rational(77520,1), 'twoM': -5},
                                {
                                    'e': (Rational(100776,1) + Rational(201552,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -1
                                },
                                {'e': Rational(41990,1), 'twoM': 3},
                                {'e': Rational(663,1), 'twoM': 19}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': Rational(-663,1), 'twoM': -19},
                                {'e': Rational(-41990,1), 'twoM': -3},
                                {
                                    'e': (Rational(-100776,1) + Rational(-201552,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 1
                                },
                                {'e': Rational(-77520,1), 'twoM': 5},
                                {
                                    'e': (Rational(-25840,1) + Rational(-51680,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 9
                                },
                                {'e': Rational(-6555,1), 'twoM': 13},
                                {
                                    'e': (Rational(-360,1) + Rational(-720,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 17
                                },
                                {'e': Rational(-248,1), 'twoM': 21}
                            ],
                            'mu': 4
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(4443,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -19},
                                {
                                    'e': (Rational(-109502,1)*exp(2*pi*I*Rational(1,12)) + Rational(54751,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -15
                                },
                                {'e': (Rational(-594626,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3},
                                {
                                    'e': (Rational(-620364,1)*exp(2*pi*I*Rational(1,12)) + Rational(310182,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 1
                                },
                                {'e': (Rational(620568,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 5},
                                {
                                    'e': (Rational(413712,1)*exp(2*pi*I*Rational(1,12)) + Rational(-206856,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 9
                                },
                                {'e': (Rational(-193905,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 13},
                                {
                                    'e': (Rational(-11526,1)*exp(2*pi*I*Rational(1,12)) + Rational(5763,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 17
                                },
                                {'e': (Rational(-320,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 21}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-320,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -21},
                                {
                                    'e': (Rational(-11526,1)*exp(2*pi*I*Rational(1,12)) + Rational(5763,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -17
                                },
                                {'e': (Rational(-193905,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -13},
                                {
                                    'e': (Rational(413712,1)*exp(2*pi*I*Rational(1,12)) + Rational(-206856,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -9
                                },
                                {'e': (Rational(620568,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5},
                                {
                                    'e': (Rational(-620364,1)*exp(2*pi*I*Rational(1,12)) + Rational(310182,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -1
                                },
                                {'e': (Rational(-594626,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3},
                                {
                                    'e': (Rational(-109502,1)*exp(2*pi*I*Rational(1,12)) + Rational(54751,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 15
                                },
                                {'e': (Rational(4443,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 19}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': (Rational(320,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -21},
                                {
                                    'e': (Rational(-11526,1)*exp(2*pi*I*Rational(1,12)) + Rational(5763,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -17
                                },
                                {'e': (Rational(193905,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -13},
                                {
                                    'e': (Rational(413712,1)*exp(2*pi*I*Rational(1,12)) + Rational(-206856,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -9
                                },
                                {'e': (Rational(-620568,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5},
                                {
                                    'e': (Rational(-620364,1)*exp(2*pi*I*Rational(1,12)) + Rational(310182,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -1
                                },
                                {'e': (Rational(594626,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3},
                                {
                                    'e': (Rational(-109502,1)*exp(2*pi*I*Rational(1,12)) + Rational(54751,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 15
                                },
                                {'e': (Rational(-4443,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 19}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': (Rational(4443,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -19},
                                {
                                    'e': (Rational(109502,1)*exp(2*pi*I*Rational(1,12)) + Rational(-54751,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': -15
                                },
                                {'e': (Rational(-594626,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3},
                                {
                                    'e': (Rational(620364,1)*exp(2*pi*I*Rational(1,12)) + Rational(-310182,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 1
                                },
                                {'e': (Rational(620568,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 5},
                                {
                                    'e': (Rational(-413712,1)*exp(2*pi*I*Rational(1,12)) + Rational(206856,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 9
                                },
                                {'e': (Rational(-193905,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 13},
                                {
                                    'e': (Rational(11526,1)*exp(2*pi*I*Rational(1,12)) + Rational(-5763,1)*exp(2*pi*I*Rational(3,12))),
                                    'twoM': 17
                                },
                                {'e': (Rational(-320,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 21}
                            ],
                            'mu': 4
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(363,1), 'twoM': -19},
                                {
                                    'e': (Rational(-9020,1) + Rational(-18040,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -15
                                },
                                {'e': Rational(-102831,1), 'twoM': -11},
                                {'e': Rational(167310,1), 'twoM': -3},
                                {
                                    'e': (Rational(56680,1) + Rational(113360,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 1
                                },
                                {'e': Rational(-53310,1), 'twoM': 5},
                                {
                                    'e': (Rational(-50784,1) + Rational(-101568,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 9
                                },
                                {'e': Rational(-13065,1), 'twoM': 13},
                                {
                                    'e': (Rational(4660,1) + Rational(9320,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 17
                                },
                                {'e': Rational(-3,1), 'twoM': 21}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-3,1), 'twoM': -21},
                                {
                                    'e': (Rational(4660,1) + Rational(9320,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -17
                                },
                                {'e': Rational(-13065,1), 'twoM': -13},
                                {
                                    'e': (Rational(-50784,1) + Rational(-101568,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -9
                                },
                                {'e': Rational(-53310,1), 'twoM': -5},
                                {
                                    'e': (Rational(56680,1) + Rational(113360,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -1
                                },
                                {'e': Rational(167310,1), 'twoM': 3},
                                {'e': Rational(-102831,1), 'twoM': 11},
                                {
                                    'e': (Rational(-9020,1) + Rational(-18040,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 15
                                },
                                {'e': Rational(363,1), 'twoM': 19}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(-3,1), 'twoM': -21},
                                {
                                    'e': (Rational(-4660,1) + Rational(-9320,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -17
                                },
                                {'e': Rational(-13065,1), 'twoM': -13},
                                {
                                    'e': (Rational(50784,1) + Rational(101568,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -9
                                },
                                {'e': Rational(-53310,1), 'twoM': -5},
                                {
                                    'e': (Rational(-56680,1) + Rational(-113360,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -1
                                },
                                {'e': Rational(167310,1), 'twoM': 3},
                                {'e': Rational(-102831,1), 'twoM': 11},
                                {
                                    'e': (Rational(9020,1) + Rational(18040,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 15
                                },
                                {'e': Rational(363,1), 'twoM': 19}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': Rational(-363,1), 'twoM': -19},
                                {
                                    'e': (Rational(-9020,1) + Rational(-18040,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -15
                                },
                                {'e': Rational(102831,1), 'twoM': -11},
                                {'e': Rational(-167310,1), 'twoM': -3},
                                {
                                    'e': (Rational(56680,1) + Rational(113360,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 1
                                },
                                {'e': Rational(53310,1), 'twoM': 5},
                                {
                                    'e': (Rational(-50784,1) + Rational(-101568,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 9
                                },
                                {'e': Rational(13065,1), 'twoM': 13},
                                {
                                    'e': (Rational(4660,1) + Rational(9320,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 17
                                },
                                {'e': Rational(3,1), 'twoM': 21}
                            ],
                            'mu': 4
                        }
                    ]
                },
                {
                    'corepresentation': '1G3h',
                    'dim': 4,
                    'from': {'irrep': '1G3hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(7,1) + Rational(14,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -19},
                                {'e': Rational(14,1), 'twoM': -15},
                                {
                                    'e': (Rational(-77,1) + Rational(-154,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -11
                                },
                                {'e': Rational(-1368,1), 'twoM': -7},
                                {
                                    'e': (Rational(-546,1) + Rational(-1092,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -3
                                },
                                {'e': Rational(-364,1), 'twoM': 1},
                                {'e': (Rational(14,1) + Rational(28,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 5},
                                {'e': Rational(168,1), 'twoM': 9},
                                {'e': (Rational(91,1) + Rational(182,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 13},
                                {'e': Rational(14,1), 'twoM': 17},
                                {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 21}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -21},
                                {'e': Rational(14,1), 'twoM': -17},
                                {'e': (Rational(91,1) + Rational(182,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -13},
                                {'e': Rational(168,1), 'twoM': -9},
                                {'e': (Rational(14,1) + Rational(28,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -5},
                                {'e': Rational(-364,1), 'twoM': -1},
                                {
                                    'e': (Rational(-546,1) + Rational(-1092,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': 3
                                },
                                {'e': Rational(-1368,1), 'twoM': 7},
                                {'e': (Rational(-77,1) + Rational(-154,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 11},
                                {'e': Rational(14,1), 'twoM': 15},
                                {'e': (Rational(7,1) + Rational(14,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 19}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -21},
                                {'e': Rational(14,1), 'twoM': -17},
                                {
                                    'e': (Rational(-91,1) + Rational(-182,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -13
                                },
                                {'e': Rational(168,1), 'twoM': -9},
                                {'e': (Rational(-14,1) + Rational(-28,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -5},
                                {'e': Rational(-364,1), 'twoM': -1},
                                {'e': (Rational(546,1) + Rational(1092,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 3},
                                {'e': Rational(-1368,1), 'twoM': 7},
                                {'e': (Rational(77,1) + Rational(154,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 11},
                                {'e': Rational(14,1), 'twoM': 15},
                                {'e': (Rational(-7,1) + Rational(-14,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 19}
                            ],
                            'mu': 3
                        },
                        {
                            'components': [
                                {'e': (Rational(7,1) + Rational(14,1)*exp(2*pi*I*Rational(1,3))), 'twoM': -19},
                                {'e': Rational(-14,1), 'twoM': -15},
                                {
                                    'e': (Rational(-77,1) + Rational(-154,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -11
                                },
                                {'e': Rational(1368,1), 'twoM': -7},
                                {
                                    'e': (Rational(-546,1) + Rational(-1092,1)*exp(2*pi*I*Rational(1,3))),
                                    'twoM': -3
                                },
                                {'e': Rational(364,1), 'twoM': 1},
                                {'e': (Rational(14,1) + Rational(28,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 5},
                                {'e': Rational(-168,1), 'twoM': 9},
                                {'e': (Rational(91,1) + Rational(182,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 13},
                                {'e': Rational(-14,1), 'twoM': 17},
                                {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'twoM': 21}
                            ],
                            'mu': 4
                        }
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2Th#/subduction_basis',
        'full_set': 'double/2Th#/subduction_basis/full_set',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            {'1G3h': 0, 'E1h': 1},
            {'1G3h': 1, 'E1h': 0},
            {'1G3h': 1, 'E1h': 1},
            {'1G3h': 1, 'E1h': 2},
            {'1G3h': 2, 'E1h': 1},
            {'1G3h': 2, 'E1h': 2},
            {'1G3h': 2, 'E1h': 3}
        ],
        'twoJ_max': 13,
        'u': [
            {'1G3h': 0, 'E1h': 1},
            {'1G3h': 1, 'E1h': 0},
            {'1G3h': 1, 'E1h': 1},
            {'1G3h': 1, 'E1h': 2},
            {'1G3h': 2, 'E1h': 1},
            {'1G3h': 2, 'E1h': 2},
            {'1G3h': 2, 'E1h': 3}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/Th-T#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n14',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n14',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n14',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n14',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n09',
                'class_size': 6,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n09',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n11',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n11',
                'order': 3,
                'record': 'double/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n01'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n12',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n14',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n14',
                'order': 4,
                'record': 'magnetic-double/2S2-C1#',
                'symbol': '2S_2(C_1)'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n01', 'n02'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n12',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n11',
                'class_size': 4,
                'covers': ['n01', 'n03'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n11',
                'order': 6,
                'record': 'double/2C3#',
                'symbol': '2C_3'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n04'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n14',
                'order': 8,
                'record': 'double/2D2#',
                'symbol': '2D_2'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n04', 'n05', 'n06'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n12',
                'order': 8,
                'record': 'magnetic-double/2C2h-C2#',
                'symbol': '2C_2h(C_2)'
            },
            {
                'centralizer': 'n05',
                'class_size': 3,
                'covers': ['n04', 'n06'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n12',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n11',
                'class_size': 4,
                'covers': ['n05', 'n07'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n11',
                'order': 12,
                'record': 'magnetic-double/2S6-C3#',
                'symbol': '2S_6(C_3)'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n08', 'n09', 'n10'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n14',
                'order': 16,
                'record': 'magnetic-double/2D2h-D2#',
                'symbol': '2D_2h(D_2)'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n07', 'n08'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n10',
                'normal': True,
                'normalizer': 'n14',
                'order': 24,
                'record': 'double/2T#',
                'symbol': '2T'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n11', 'n12', 'n13'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n14',
                'order': 48,
                'record': 'magnetic-double/2Th-T#',
                'symbol': '2T_h(T)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': 'E1h',
            'symmetrized_cube': [{'corepresentation': '1G3h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'T', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E', 'multiplicity': 1},
                {'corepresentation': 'T', 'multiplicity': 1}
            ],
            'corepresentation': '1G3h',
            'symmetrized_cube': [
                {'corepresentation': 'E1h', 'multiplicity': 2},
                {'corepresentation': '1G3h', 'multiplicity': 4}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': 'T', 'multiplicity': 3}
            ]
        }
    ],
    'unitary_irreps': 'double/2T#/character_table/irreps',
    'vector_corepresentations': 'magnetic/Th-T#/corepresentations',
    'vector_products': 'magnetic/Th-T#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 5, '1,3': 3, '2,1': 5, '2,2': 4, '3,1': 3},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 5, '1,3': 3, '2,1': 5, '2,2': 4, '3,1': 3},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 7, '2,1': 5, '2,2': 4, '3,1': 7},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 7, '2,1': 1, '2,2': 4, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1h',
            'series': {
                'axial_even': {'denominator': [2, 3, 4], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1, 1, 0, 2, 0, 2, 1, 1]},
                'polar_even': {'denominator': [2, 4, 6], 'numerator': [1, 1, 0, 2, 0, 2, 1, 1]},
                'polar_odd': {'denominator': [2, 3, 4], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 5, '1,2': 16, '1,3': 16, '2,1': 16, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 16, '1,3': 16, '2,1': 16, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 8, '1,3': 24, '2,1': 16, '2,2': 20, '3,1': 24},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 16, '1,3': 24, '2,1': 8, '2,2': 20, '3,1': 24},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1G3h',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [1, 3, 2, 4, 2, 2, 1, 1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 3, 2, 4, 2, 2, 1, 1]},
                'polar_odd': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 5, '1,3': 3, '2,1': 5, '2,2': 4, '3,1': 3},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 5, '1,3': 3, '2,1': 5, '2,2': 4, '3,1': 3},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 7, '2,1': 5, '2,2': 4, '3,1': 7},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 7, '2,1': 1, '2,2': 4, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [2, 3, 4], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1, 1, 0, 2, 0, 2, 1, 1]},
                'polar_even': {'denominator': [2, 4, 6], 'numerator': [1, 1, 0, 2, 0, 2, 1, 1]},
                'polar_odd': {'denominator': [2, 3, 4], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 5, '1,2': 16, '1,3': 16, '2,1': 16, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 16, '1,3': 16, '2,1': 16, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 8, '1,3': 24, '2,1': 16, '2,2': 20, '3,1': 24},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 16, '1,3': 24, '2,1': 8, '2,2': 20, '3,1': 24},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [1, 3, 2, 4, 2, 2, 1, 1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 3, 2, 4, 2, 2, 1, 1]},
                'polar_odd': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]}
            }
        }
    ]
}
