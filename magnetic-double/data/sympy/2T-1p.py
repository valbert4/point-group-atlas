# 2T-1p (2T1'): data/json/2T-1p.json as a Python dict of SymPy values.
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
            'ambivalent': True,
            'class': 'C2',
            'element_order': 2,
            'inverse_class': 'C2',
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
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 4}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 3}, {'e': Rational(1,1), 'i': 2, 'k': 2}]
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
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 3},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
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
                                    {'e': Rational(1,1), 'i': 1, 'k': 3},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 2
                                    },
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 3},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 4}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': Rational(-1,1), 'i': 1, 'k': 4},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    },
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 4},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 3}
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
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 3},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 3},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 3, 'k': 1},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 3,
                                        'k': 4
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 4},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 4},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 3, 'k': 2},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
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
                                    {'e': Rational(-1,1), 'i': 1, 'k': 4},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 3}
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
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1, 'k': 4},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 2
                                    },
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 3}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 3},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 4}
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 4},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 3}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 4},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 3}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1, 'k': 2},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 3
                                    },
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 1},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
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
            'N': 'double/2T#/clebsch_gordan/products/12/couplings/0',
            'case': 'a',
            'irrep': 'E1h'
        },
        {'case': 'c', 'irrep': '1G3h', 'partner': '2G3h'}
    ],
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
        'G': 'double/2T#',
        'abstract_type': '((Z_4 x Z_2) : Z_2) : Z_3',
        'centralizer': {'normalizer_index': 24, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/T-1p#',
        'gap_smallgroup_id': [48, 33],
        'hermann_mauguin': "^d231'",
        'magnetic_type': 'II',
        'normalizer': {'index': 4, 'symbol': "2O_h1'"},
        'symbol': "2T1'",
        'symmetry_number': 'rotation/T#/group/symmetry_number'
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
                'ring': {
                    'complete': True,
                    'degree_cap': 12,
                    'generators': [
                        {'degree': 2, 'poly': {'0,0,1,1': Rational(-1,1), '1,1,0,0': Rational(1,1)}},
                        {
                            'degree': 4,
                            'poly': {
                                '0,0,0,4': Rational(1,1),
                                '0,0,4,0': Rational(-3,1),
                                '0,1,2,1': Rational(-24,1),
                                '0,2,0,2': Rational(-6,1),
                                '0,4,0,0': Rational(-3,1),
                                '1,2,1,0': Rational(-24,1),
                                '2,0,2,0': Rational(-6,1),
                                '4,0,0,0': Rational(1,1)
                            }
                        },
                        {
                            'degree': 4,
                            'poly': {
                                '0,1,0,3': Rational(1,1),
                                '0,2,2,0': Rational(-9,1),
                                '0,3,0,1': Rational(3,1),
                                '1,0,3,0': Rational(3,1),
                                '2,0,0,2': Rational(1,1),
                                '3,0,1,0': Rational(1,1)
                            }
                        },
                        {
                            'degree': 4,
                            'poly': {
                                '0,0,2,2': Rational(1,1),
                                '0,2,2,0': Rational(3,1),
                                '0,3,0,1': Rational(-4,1),
                                '1,0,3,0': Rational(-4,1),
                                '1,1,1,1': Rational(4,1),
                                '2,0,0,2': Rational(-1,1),
                                '2,2,0,0': Rational(1,1)
                            }
                        },
                        {
                            'degree': 4,
                            'poly': {
                                '0,0,4,0': Rational(1,1),
                                '0,1,2,1': Rational(-1,1),
                                '0,2,0,2': Rational(-1,1),
                                '0,4,0,0': Rational(1,1),
                                '1,0,1,2': Rational(1,1),
                                '1,2,1,0': Rational(-1,1),
                                '2,0,2,0': Rational(-1,1),
                                '2,1,0,1': Rational(1,1)
                            }
                        },
                        {
                            'degree': 6,
                            'poly': {
                                '0,0,1,5': Rational(-1,1),
                                '0,0,5,1': Rational(9,1),
                                '0,2,1,3': Rational(30,1),
                                '0,4,1,1': Rational(-45,1),
                                '1,1,0,4': Rational(-5,1),
                                '1,1,4,0': Rational(45,1),
                                '1,3,0,2': Rational(30,1),
                                '1,5,0,0': Rational(-9,1),
                                '2,0,3,1': Rational(-30,1),
                                '3,1,2,0': Rational(-30,1),
                                '4,0,1,1': Rational(5,1),
                                '5,1,0,0': Rational(1,1)
                            }
                        },
                        {
                            'degree': 6,
                            'poly': {
                                '0,1,5,0': Rational(18,1),
                                '0,3,1,2': Rational(-30,1),
                                '0,5,1,0': Rational(-18,1),
                                '1,0,0,5': Rational(-1,1),
                                '1,0,4,1': Rational(15,1),
                                '1,4,0,1': Rational(-15,1),
                                '2,1,3,0': Rational(30,1),
                                '5,0,0,1': Rational(1,1)
                            }
                        },
                        {
                            'degree': 6,
                            'poly': {
                                '0,1,1,4': Rational(-1,1),
                                '0,1,5,0': Rational(3,1),
                                '0,3,1,2': Rational(4,1),
                                '0,5,1,0': Rational(-3,1),
                                '1,0,4,1': Rational(-2,1),
                                '1,2,0,3': Rational(-2,1),
                                '1,4,0,1': Rational(2,1),
                                '2,1,3,0': Rational(-4,1),
                                '3,0,2,1': Rational(2,1),
                                '4,1,1,0': Rational(1,1)
                            }
                        }
                    ],
                    'primary': {'degrees': [2, 4, 4, 6], 'generators': [0, 1, 2, 5]}
                }
            }
        ],
        'molien': 'double/2T#/invariants/molien',
        'two_vectors': 'magnetic/T-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/T-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2T-1p.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E1h',
                'operators': {
                    'even': [{'corepresentation': 'A', 'multiplicity': 1}],
                    'odd': [{'corepresentation': 'T', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1, 2], 'magnetic-toroidal': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 1, 1]},
                    'electric-toroidal': {'count': [1, 0, 0, 1, 1]},
                    'magnetic': {'count': [0, 1, 1, 2, 2]},
                    'magnetic-toroidal': {'count': [0, 1, 1, 2, 2]}
                },
                'series': {
                    'electric': {'denominator': [3, 4], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [3, 4], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 2], 'numerator': [0, 1]}
                }
            },
            {
                'blocks': ['1G3h', '2G3h'],
                'case': 'c',
                'dimension': 4,
                'kramers': True,
                'level': '1G3h',
                'operators': {
                    'even': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': '1E', 'multiplicity': 1},
                        {'corepresentation': 'T', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': 'T', 'multiplicity': 3}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 1, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 9,
                    'splits_first_order': {
                        'electric': [1, 2],
                        'electric-toroidal': [1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 3, 3, 5]},
                    'electric-toroidal': {'count': [1, 1, 3, 3, 5]},
                    'magnetic': {'count': [1, 3, 3, 7, 7]},
                    'magnetic-toroidal': {'count': [1, 3, 3, 7, 7]}
                },
                'series': {
                    'electric': {'denominator': [1, 2], 'numerator': [1, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 2], 'numerator': [1, 0, 1]},
                    'magnetic': {'denominator': [1, 6], 'numerator': [1, 2, 0, 4, 0, 2, 1]},
                    'magnetic-toroidal': {'denominator': [1, 6], 'numerator': [1, 2, 0, 4, 0, 2, 1]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'even': [{'corepresentation': 'A', 'multiplicity': 1}],
                    'odd': [{'corepresentation': 'T', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1, 2], 'magnetic-toroidal': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 1, 1]},
                    'electric-toroidal': {'count': [1, 0, 0, 1, 1]},
                    'magnetic': {'count': [0, 1, 1, 2, 2]},
                    'magnetic-toroidal': {'count': [0, 1, 1, 2, 2]}
                },
                'series': {
                    'electric': {'denominator': [3, 4], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [3, 4], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 2], 'numerator': [0, 1]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': '1E', 'multiplicity': 1},
                        {'corepresentation': 'T', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': 'T', 'multiplicity': 3}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 1, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 9,
                    'splits_first_order': {
                        'electric': [1, 2],
                        'electric-toroidal': [1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 3, 3, 5]},
                    'electric-toroidal': {'count': [1, 1, 3, 3, 5]},
                    'magnetic': {'count': [1, 3, 3, 7, 7]},
                    'magnetic-toroidal': {'count': [1, 3, 3, 7, 7]}
                },
                'series': {
                    'electric': {'denominator': [1, 2], 'numerator': [1, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 2], 'numerator': [1, 0, 1]},
                    'magnetic': {'denominator': [1, 6], 'numerator': [1, 2, 0, 4, 0, 2, 1]},
                    'magnetic-toroidal': {'denominator': [1, 6], 'numerator': [1, 2, 0, 4, 0, 2, 1]}
                }
            }
        ]
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'spin_orbitals': 'double/2T#/spin_orbitals',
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
        'lattice': 'magnetic/T-1p#/subgroup_lattice',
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
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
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
                'magnetic_type': 'II',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n14',
                'order': 4,
                'record': 'magnetic-double/2C1-1p#',
                'symbol': "2C_11'"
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
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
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
                'magnetic_type': 'II',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n12',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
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
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n11',
                'class_size': 4,
                'covers': ['n05', 'n07'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n11',
                'order': 12,
                'record': 'magnetic-double/2C3-1p#',
                'symbol': "2C_31'"
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n08', 'n09', 'n10'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n14',
                'order': 16,
                'record': 'magnetic-double/2D2-1p#',
                'symbol': "2D_21'"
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
                'magnetic_type': 'II',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n14',
                'order': 48,
                'record': 'magnetic-double/2T-1p#',
                'symbol': "2T1'"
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
    'vector_corepresentations': 'magnetic/T-1p#/corepresentations',
    'vector_products': 'magnetic/T-1p#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 7, '2,1': 1, '2,2': 4, '3,1': 7},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 5, '1,3': 3, '2,1': 5, '2,2': 4, '3,1': 3},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 5, '1,3': 3, '2,1': 5, '2,2': 4, '3,1': 3},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 7, '2,1': 5, '2,2': 4, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1h',
            'series': {
                'axial_even': {'denominator': [2, 3, 4], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1, 1, 0, 2, 0, 2, 1, 1]},
                'polar_even': {'denominator': [2, 3, 4], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 4, 6], 'numerator': [1, 1, 0, 2, 0, 2, 1, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 7, '1,2': 16, '1,3': 24, '2,1': 8, '2,2': 20, '3,1': 24},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 16, '1,3': 16, '2,1': 16, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 16, '1,3': 16, '2,1': 16, '2,2': 20, '3,1': 16},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 8, '1,3': 24, '2,1': 16, '2,2': 20, '3,1': 24},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1G3h',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [1, 3, 2, 4, 2, 2, 1, 1]},
                'polar_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 3, 2, 4, 2, 2, 1, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 7, '2,1': 1, '2,2': 4, '3,1': 7},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 5, '1,3': 3, '2,1': 5, '2,2': 4, '3,1': 3},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 5, '1,3': 3, '2,1': 5, '2,2': 4, '3,1': 3},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 7, '2,1': 5, '2,2': 4, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [2, 3, 4], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1, 1, 0, 2, 0, 2, 1, 1]},
                'polar_even': {'denominator': [2, 3, 4], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 4, 6], 'numerator': [1, 1, 0, 2, 0, 2, 1, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 7, '1,2': 16, '1,3': 24, '2,1': 8, '2,2': 20, '3,1': 24},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 16, '1,3': 16, '2,1': 16, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 16, '1,3': 16, '2,1': 16, '2,2': 20, '3,1': 16},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 8, '1,3': 24, '2,1': 16, '2,2': 20, '3,1': 24},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [1, 3, 2, 4, 2, 2, 1, 1]},
                'polar_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 3, 2, 4, 2, 2, 1, 1]}
            }
        }
    ]
}
