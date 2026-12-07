# 2Td-T (2T_d(T)): data/json/2Td-T.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': False,
            'class': 'S4',
            'element_order': 8,
            'inverse_class': 'bS4',
            'power_map': 'C2'
        },
        {
            'ambivalent': False,
            'class': 'bS4',
            'element_order': 8,
            'inverse_class': 'S4',
            'power_map': 'C2'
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
        'corepresentations': ['A', '1E', '2E', 'T', 'E1h', '1G3h', '2G3h'],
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
                'a': 'A',
                'b': '2G3h',
                'couplings': [
                    {
                        'c': '2G3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2T#/clebsch_gordan/products/2/couplings/0',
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
                        'c': '2G3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E',
                'b': '2G3h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': '2G3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E',
                'b': '1G3h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2T#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E',
                'b': '2G3h',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': '1G3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}
                                ]
                            }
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
                        'phase': '1',
                        'pointer': 'double/2T#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(3,1),
                        'c': '1G3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 2
                                    },
                                    {'e': Rational(-1,1), 'i': 3, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    },
                                    {'e': Rational(1,1), 'i': 3, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(6,1) + Rational(-6,1)*exp(2*pi*I*Rational(1,12)) + Rational(3,1)*exp(2*pi*I*Rational(3,12))),
                        'c': '2G3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1, 'k': 1},
                                    {
                                        'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    },
                                    {
                                        'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(2,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 3,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1, 'k': 2},
                                    {
                                        'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 2
                                    },
                                    {
                                        'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(2,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 3,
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
                'a': 'T',
                'b': '1G3h',
                'couplings': [
                    {
                        'N': Rational(3,1),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 3, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 1},
                                    {'e': Rational(1,1), 'i': 3, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1G3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2T#/clebsch_gordan/products/10/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(6,1) + Rational(6,1)*exp(2*pi*I*Rational(1,12)) + Rational(-3,1)*exp(2*pi*I*Rational(3,12))),
                        'c': '2G3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 1
                                    },
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 1},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(2,12))),
                                        'i': 3,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 2},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(2,12))),
                                        'i': 3,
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
                'a': 'T',
                'b': '2G3h',
                'couplings': [
                    {
                        'N': (Rational(6,1) + Rational(-6,1)*exp(2*pi*I*Rational(1,12)) + Rational(3,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'E1h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 1
                                    },
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 1},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(2,12))),
                                        'i': 3,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 2},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(2,12))),
                                        'i': 3,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(6,1) + Rational(6,1)*exp(2*pi*I*Rational(1,12)) + Rational(-3,1)*exp(2*pi*I*Rational(3,12))),
                        'c': '1G3h',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1, 'k': 1},
                                    {
                                        'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    },
                                    {
                                        'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(2,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 3,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1, 'k': 2},
                                    {
                                        'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 2
                                    },
                                    {
                                        'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(2,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 3,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '2G3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2T#/clebsch_gordan/products/11/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E1h',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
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
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': '1G3h',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': '1E',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(4,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'T',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 1
                                    },
                                    {
                                        'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {
                                        'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(2,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {
                                        'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(2,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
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
                'a': 'E1h',
                'b': '2G3h',
                'couplings': [
                    {
                        'c': '2E',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2T#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'T',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1G3h',
                'b': '1G3h',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': '2E',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(4,1) + Rational(4,1)*exp(2*pi*I*Rational(1,12)) + Rational(-2,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'T',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 1
                                    },
                                    {
                                        'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(2,12))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(2,12))),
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
                'a': '1G3h',
                'b': '2G3h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2T#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2T#/clebsch_gordan/products/16/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2G3h',
                'b': '2G3h',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': '1E',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(4,1) + Rational(4,1)*exp(2*pi*I*Rational(1,12)) + Rational(-2,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'T',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 1
                                    },
                                    {
                                        'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {
                                        'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(2,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {
                                        'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(2,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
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
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(0,1)
            ]
        ],
        'classes': [['E'], ['bE'], ['C3'], ['bC3'], ['C32'], ['bC32'], ['C2']],
        'rows': [['E1h'], ['1G3h'], ['2G3h']]
    },
    'corepresentations': [
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))],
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
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,4)))],
                    [Rational(1,1), Rational(0,1)]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': '1G3h'
        },
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))],
                    [Rational(1,1), Rational(0,1)]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': '2G3h'
        }
    ],
    'frame': 'magnetic/Td-T#/frame',
    'fusion': {
        'corepresentations': ['A', '1E', '2E', 'T', 'E1h', '1G3h', '2G3h'],
        'products': [
            {'a': 'A', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1G3h', 'terms': [{'corepresentation': '1G3h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2G3h', 'terms': [{'corepresentation': '2G3h', 'multiplicity': 1}]},
            {'a': '1E', 'b': 'E1h', 'terms': [{'corepresentation': '1G3h', 'multiplicity': 1}]},
            {
                'a': '1E',
                'b': '1G3h',
                'terms': [{'corepresentation': '2G3h', 'multiplicity': 1}]
            },
            {'a': '1E', 'b': '2G3h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': '2E', 'b': 'E1h', 'terms': [{'corepresentation': '2G3h', 'multiplicity': 1}]},
            {'a': '2E', 'b': '1G3h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {
                'a': '2E',
                'b': '2G3h',
                'terms': [{'corepresentation': '1G3h', 'multiplicity': 1}]
            },
            {
                'a': 'T',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': '1G3h', 'multiplicity': 1},
                    {'corepresentation': '2G3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T',
                'b': '1G3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': '1G3h', 'multiplicity': 1},
                    {'corepresentation': '2G3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T',
                'b': '2G3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': '1G3h', 'multiplicity': 1},
                    {'corepresentation': '2G3h', 'multiplicity': 1}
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
                    {'corepresentation': 'T', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': '2G3h',
                'terms': [
                    {'corepresentation': '2E', 'multiplicity': 1},
                    {'corepresentation': 'T', 'multiplicity': 1}
                ]
            },
            {
                'a': '1G3h',
                'b': '1G3h',
                'terms': [
                    {'corepresentation': '2E', 'multiplicity': 1},
                    {'corepresentation': 'T', 'multiplicity': 1}
                ]
            },
            {
                'a': '1G3h',
                'b': '2G3h',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 1},
                    {'corepresentation': 'T', 'multiplicity': 1}
                ]
            },
            {
                'a': '2G3h',
                'b': '2G3h',
                'terms': [
                    {'corepresentation': '1E', 'multiplicity': 1},
                    {'corepresentation': 'T', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2Td#',
        'H': 'double/2T#',
        'abstract_type': 'GL(2,3)',
        'centralizer': {'normalizer_index': 24, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/Td-T#',
        'gap_smallgroup_id': [48, 29],
        'hermann_mauguin': "^d-4'3m'",
        'magnetic_type': 'III',
        'node': 'n11',
        'normalizer': {'index': 4, 'symbol': "2O_h1'"},
        'symbol': '2T_d(T)',
        'symmetry_number': 'rotation/Td#/group/symmetry_number'
    },
    'invariants': {
        'two_vectors': 'magnetic/Td-T#/invariants/two_vectors',
        'vector_pairs': 'magnetic/Td-T#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2Td-T.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E1h',
                'operators': {
                    'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'T2', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [1, 2], 'magnetic': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 2, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 1]},
                    'magnetic': {'count': [1, 1, 1, 2, 2]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1, 3], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 3], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 3], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [1, 3], 'numerator': [0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': '1G3h',
                'operators': {
                    'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'T2', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [1, 2], 'magnetic': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 2, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 1]},
                    'magnetic': {'count': [1, 1, 1, 2, 2]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1, 3], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 3], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 3], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [1, 3], 'numerator': [0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': '2G3h',
                'operators': {
                    'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'T2', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [1, 2], 'magnetic': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 2, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 1]},
                    'magnetic': {'count': [1, 1, 1, 2, 2]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1, 3], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 3], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 3], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [1, 3], 'numerator': [0, 0, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'kramers': False,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'T2', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [1, 2], 'magnetic': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 2, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 1]},
                    'magnetic': {'count': [1, 1, 1, 2, 2]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1, 3], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 3], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 3], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [1, 3], 'numerator': [0, 0, 0, 1]}
                }
            },
            {
                'dimension': 4,
                'kramers': False,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 2},
                        {'irrep': 'E', 'multiplicity': 1},
                        {'irrep': 'T1', 'multiplicity': 1},
                        {'irrep': 'T2', 'multiplicity': 3}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 9,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 3, 4, 6, 7]},
                    'electric-toroidal': {'count': [0, 1, 2, 4, 5]},
                    'magnetic': {'count': [2, 3, 4, 6, 7]},
                    'magnetic-toroidal': {'count': [0, 1, 2, 4, 5]}
                },
                'series': {
                    'electric': {'denominator': [1, 3], 'numerator': [2, 1, 1]},
                    'electric-toroidal': {'denominator': [1, 3], 'numerator': [0, 1, 1, 2]},
                    'magnetic': {'denominator': [1, 3], 'numerator': [2, 1, 1]},
                    'magnetic-toroidal': {'denominator': [1, 3], 'numerator': [0, 1, 1, 2]}
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': 'E1h',
            'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'T2', 'multiplicity': 1}]
        },
        {
            'corepresentation': '1G3h',
            'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'T2', 'multiplicity': 1}]
        },
        {
            'corepresentation': '2G3h',
            'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'T2', 'multiplicity': 1}]
        }
    ],
    'monomorphism': {
        'map': [0, 1, 2, 3, 6, 7, 10, 11, 14, 15, 4, 5, 8, 9, 12, 13, 16, 17, 18, 19, 20, 21, 22, 23]
    },
    'representative': 24,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C3', 'elements': [2, 4, 6, 8, 10, 12, 14, 16], 'sign': 1},
        {'class': 'bC3', 'elements': [3, 5, 7, 9, 11, 13, 15, 17], 'sign': 1},
        {'class': 'C2', 'elements': [18, 19, 20, 21, 22, 23], 'sign': 1},
        {'class': 'S4', 'elements': [24, 26, 28, 30, 32, 34], 'sign': -1},
        {'class': 'bS4', 'elements': [25, 27, 29, 31, 33, 35], 'sign': -1},
        {
            'class': 'sd',
            'elements': [36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47],
            'sign': -1
        }
    ],
    'splitting': [
        {'irrep': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
        {'irrep': 'E5h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
        {
            'irrep': 'G3h',
            'terms': [
                {'corepresentation': '1G3h', 'multiplicity': 1},
                {'corepresentation': '2G3h', 'multiplicity': 1}
            ]
        }
    ],
    'subduction_corepresentations': {
        'g': [
            {'1G3h': 0, '2G3h': 0, 'E1h': 1},
            {'1G3h': 1, '2G3h': 1, 'E1h': 0},
            {'1G3h': 1, '2G3h': 1, 'E1h': 1},
            {'1G3h': 1, '2G3h': 1, 'E1h': 2},
            {'1G3h': 2, '2G3h': 2, 'E1h': 1},
            {'1G3h': 2, '2G3h': 2, 'E1h': 2},
            {'1G3h': 2, '2G3h': 2, 'E1h': 3}
        ],
        'twoJ_max': 13,
        'u': [
            {'1G3h': 0, '2G3h': 0, 'E1h': 1},
            {'1G3h': 1, '2G3h': 1, 'E1h': 0},
            {'1G3h': 1, '2G3h': 1, 'E1h': 1},
            {'1G3h': 1, '2G3h': 1, 'E1h': 2},
            {'1G3h': 2, '2G3h': 2, 'E1h': 1},
            {'1G3h': 2, '2G3h': 2, 'E1h': 2},
            {'1G3h': 2, '2G3h': 2, 'E1h': 3}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/Td-T#/subgroup_lattice',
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
                'class_size': 12,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n05',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n06',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n12',
                'order': 3,
                'record': 'double/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n10',
                'class_size': 3,
                'covers': ['n01'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n13',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n05',
                'class_size': 6,
                'covers': ['n01', 'n02'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n11',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n06',
                'class_size': 4,
                'covers': ['n01', 'n03'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n12',
                'order': 6,
                'record': 'double/2C3#',
                'symbol': '2C_3'
            },
            {
                'centralizer': 'n01',
                'class_size': 4,
                'covers': ['n02', 'n03'],
                'id': 'n07',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n12',
                'order': 6,
                'record': 'magnetic-double/C3v-C3#',
                'symbol': 'C_3v(C_3)'
            },
            {
                'centralizer': 'n01',
                'class_size': 4,
                'covers': ['n02', 'n03'],
                'id': 'n08',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n12',
                'order': 6,
                'record': 'magnetic-double/C3v-C3#',
                'symbol': 'C_3v(C_3)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n04'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 8,
                'record': 'double/2D2#',
                'symbol': '2D_2'
            },
            {
                'centralizer': 'n10',
                'class_size': 3,
                'covers': ['n04'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n13',
                'order': 8,
                'record': 'magnetic-double/2S4-C2#',
                'symbol': '2S_4(C_2)'
            },
            {
                'centralizer': 'n01',
                'class_size': 3,
                'covers': ['n04', 'n05'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n13',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n01',
                'class_size': 4,
                'covers': ['n05', 'n06', 'n07', 'n08'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n12',
                'order': 12,
                'record': 'magnetic-double/2C3v-C3#',
                'symbol': '2C_3v(C_3)'
            },
            {
                'centralizer': 'n01',
                'class_size': 3,
                'covers': ['n09', 'n10', 'n11'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n13',
                'order': 16,
                'record': 'magnetic-double/2D2d-D2#',
                'symbol': '2D_2d(D_2)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n06', 'n09'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n15',
                'order': 24,
                'record': 'double/2T#',
                'symbol': '2T'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n12', 'n13', 'n14'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': True,
                'normalizer': 'n15',
                'order': 48,
                'record': 'magnetic-double/2Td-T#',
                'symbol': '2T_d(T)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': 'E1h',
            'symmetrized_cube': [
                {'corepresentation': '1G3h', 'multiplicity': 1},
                {'corepresentation': '2G3h', 'multiplicity': 1}
            ],
            'symmetrized_square': [{'corepresentation': 'T', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': '2E', 'multiplicity': 1}],
            'corepresentation': '1G3h',
            'symmetrized_cube': [
                {'corepresentation': '1G3h', 'multiplicity': 1},
                {'corepresentation': '2G3h', 'multiplicity': 1}
            ],
            'symmetrized_square': [{'corepresentation': 'T', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': '1E', 'multiplicity': 1}],
            'corepresentation': '2G3h',
            'symmetrized_cube': [
                {'corepresentation': '1G3h', 'multiplicity': 1},
                {'corepresentation': '2G3h', 'multiplicity': 1}
            ],
            'symmetrized_square': [{'corepresentation': 'T', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2T#/character_table/irreps',
    'vector_corepresentations': 'magnetic/Td-T#/corepresentations',
    'vector_products': 'magnetic/Td-T#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 4, '2,1': 4, '2,2': 8, '3,1': 4},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 4, '1,3': 4, '2,1': 2, '2,2': 8, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1h',
            'series': {
                'axial_even': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 3], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2, 3], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 4, '2,1': 4, '2,2': 8, '3,1': 4},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 4, '1,3': 4, '2,1': 2, '2,2': 8, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1G3h',
            'series': {
                'axial_even': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 3], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2, 3], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 4, '2,1': 4, '2,2': 8, '3,1': 4},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 4, '1,3': 4, '2,1': 2, '2,2': 8, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2G3h',
            'series': {
                'axial_even': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 3], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2, 3], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 4, '2,1': 4, '2,2': 8, '3,1': 4},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 4, '1,3': 4, '2,1': 2, '2,2': 8, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 3], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2, 3], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 7, '1,2': 14, '1,3': 22, '2,1': 14, '2,2': 28, '3,1': 22},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 14, '1,3': 22, '2,1': 14, '2,2': 28, '3,1': 22},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 10, '1,3': 18, '2,1': 14, '2,2': 28, '3,1': 18},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 14, '1,3': 18, '2,1': 10, '2,2': 28, '3,1': 18},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 3], 'numerator': [2, 1, 2, 1, 2]},
                'axial_odd': {'denominator': [1, 2, 3], 'numerator': [2, 1, 1]},
                'polar_even': {'denominator': [1, 2, 3], 'numerator': [2, 1, 1]},
                'polar_odd': {'denominator': [2, 2, 3], 'numerator': [2, 1, 2, 1, 2]}
            }
        }
    ]
}
