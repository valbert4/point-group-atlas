# 2Oh-Th (2O_h(T_h)): data/json/2Oh-Th.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': False,
            'class': 'C4',
            'element_order': 8,
            'inverse_class': 'bC4',
            'power_map': 'C23'
        },
        {
            'ambivalent': False,
            'class': 'bC4',
            'element_order': 8,
            'inverse_class': 'C4',
            'power_map': 'C23'
        },
        {
            'ambivalent': True,
            'class': 'C26',
            'element_order': 2,
            'inverse_class': 'C26',
            'power_map': 'E'
        },
        {
            'ambivalent': False,
            'class': 'S4',
            'element_order': 8,
            'inverse_class': 'bS4',
            'power_map': 'C23'
        },
        {
            'ambivalent': False,
            'class': 'bS4',
            'element_order': 8,
            'inverse_class': 'S4',
            'power_map': 'C23'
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
        'corepresentations': ['Ag', '1Eg', '2Eg', 'Tg', 'Au', '1Eu', '2Eu', 'Tu', 'E1hg', '1G3hg', '2G3hg', 'E1hu', '1G3hu', '2G3hu'],
        'kind': 'table',
        'products': [
            {
                'a': 'Ag',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1G3hg',
                'couplings': [
                    {
                        'c': '1G3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '2G3hg',
                'couplings': [
                    {
                        'c': '2G3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1G3hu',
                'couplings': [
                    {
                        'c': '1G3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '2G3hu',
                'couplings': [
                    {
                        'c': '2G3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1Eg',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': '1G3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1Eg',
                'b': '1G3hg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': '2G3hg',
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
                'a': '1Eg',
                'b': '2G3hg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E1hg',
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
                'a': '1Eg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': '1G3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1Eg',
                'b': '1G3hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': '2G3hu',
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
                'a': '1Eg',
                'b': '2G3hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E1hu',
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
                'a': '2Eg',
                'b': 'E1hg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': '2G3hg',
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
                'a': '2Eg',
                'b': '1G3hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2Eg',
                'b': '2G3hg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': '1G3hg',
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
                'a': '2Eg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': '2G3hu',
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
                'a': '2Eg',
                'b': '1G3hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2Eg',
                'b': '2G3hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': '1G3hu',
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
                'a': 'Tg',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Th#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(9,1),
                        'c': '1G3hg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 2
                                    },
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    },
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(6,1) + Rational(-6,1)*exp(2*pi*I*Rational(1,12)) + Rational(3,1)*exp(2*pi*I*Rational(3,12))),
                        'c': '2G3hg',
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
                'a': 'Tg',
                'b': '1G3hg',
                'couplings': [
                    {
                        'N': Rational(9,1),
                        'c': 'E1hg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-2,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 2
                                    },
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    },
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1G3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Th#/clebsch_gordan/products/19/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(6,1) + Rational(6,1)*exp(2*pi*I*Rational(1,12)) + Rational(-3,1)*exp(2*pi*I*Rational(3,12))),
                        'c': '2G3hg',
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
                'a': 'Tg',
                'b': '2G3hg',
                'couplings': [
                    {
                        'N': (Rational(6,1) + Rational(-6,1)*exp(2*pi*I*Rational(1,12)) + Rational(3,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'E1hg',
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
                        'c': '1G3hg',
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
                        'c': '2G3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Th#/clebsch_gordan/products/20/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Tg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Th#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(9,1),
                        'c': '1G3hu',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 2
                                    },
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    },
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(6,1) + Rational(-6,1)*exp(2*pi*I*Rational(1,12)) + Rational(3,1)*exp(2*pi*I*Rational(3,12))),
                        'c': '2G3hu',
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
                'a': 'Tg',
                'b': '1G3hu',
                'couplings': [
                    {
                        'N': Rational(9,1),
                        'c': 'E1hu',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-2,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 2
                                    },
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    },
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1G3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Th#/clebsch_gordan/products/22/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(6,1) + Rational(6,1)*exp(2*pi*I*Rational(1,12)) + Rational(-3,1)*exp(2*pi*I*Rational(3,12))),
                        'c': '2G3hu',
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
                'a': 'Tg',
                'b': '2G3hu',
                'couplings': [
                    {
                        'N': (Rational(6,1) + Rational(-6,1)*exp(2*pi*I*Rational(1,12)) + Rational(3,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'E1hu',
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
                        'c': '1G3hu',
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
                        'c': '2G3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Th#/clebsch_gordan/products/23/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1G3hg',
                'couplings': [
                    {
                        'c': '1G3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '2G3hg',
                'couplings': [
                    {
                        'c': '2G3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1G3hu',
                'couplings': [
                    {
                        'c': '1G3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '2G3hu',
                'couplings': [
                    {
                        'c': '2G3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1Eu',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': '1G3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1Eu',
                'b': '1G3hg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': '2G3hu',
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
                'a': '1Eu',
                'b': '2G3hg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E1hu',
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
                'a': '1Eu',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': '1G3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1Eu',
                'b': '1G3hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': '2G3hg',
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
                'a': '1Eu',
                'b': '2G3hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E1hg',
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
                'a': '2Eu',
                'b': 'E1hg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': '2G3hu',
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
                'a': '2Eu',
                'b': '1G3hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2Eu',
                'b': '2G3hg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': '1G3hu',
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
                'a': '2Eu',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': '2G3hg',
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
                'a': '2Eu',
                'b': '1G3hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2Eu',
                'b': '2G3hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': '1G3hg',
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
                'a': 'Tu',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Th#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(9,1),
                        'c': '1G3hu',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 2
                                    },
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    },
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(6,1) + Rational(-6,1)*exp(2*pi*I*Rational(1,12)) + Rational(3,1)*exp(2*pi*I*Rational(3,12))),
                        'c': '2G3hu',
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
                'a': 'Tu',
                'b': '1G3hg',
                'couplings': [
                    {
                        'N': Rational(9,1),
                        'c': 'E1hu',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-2,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 2
                                    },
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    },
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1G3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Th#/clebsch_gordan/products/43/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(6,1) + Rational(6,1)*exp(2*pi*I*Rational(1,12)) + Rational(-3,1)*exp(2*pi*I*Rational(3,12))),
                        'c': '2G3hu',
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
                'a': 'Tu',
                'b': '2G3hg',
                'couplings': [
                    {
                        'N': (Rational(6,1) + Rational(-6,1)*exp(2*pi*I*Rational(1,12)) + Rational(3,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'E1hu',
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
                        'c': '1G3hu',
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
                        'c': '2G3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Th#/clebsch_gordan/products/44/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Tu',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Th#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(9,1),
                        'c': '1G3hg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 2
                                    },
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    },
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(6,1) + Rational(-6,1)*exp(2*pi*I*Rational(1,12)) + Rational(3,1)*exp(2*pi*I*Rational(3,12))),
                        'c': '2G3hg',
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
                'a': 'Tu',
                'b': '1G3hu',
                'couplings': [
                    {
                        'N': Rational(9,1),
                        'c': 'E1hg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-2,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 2
                                    },
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    },
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1G3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Th#/clebsch_gordan/products/46/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(6,1) + Rational(6,1)*exp(2*pi*I*Rational(1,12)) + Rational(-3,1)*exp(2*pi*I*Rational(3,12))),
                        'c': '2G3hg',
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
                'a': 'Tu',
                'b': '2G3hu',
                'couplings': [
                    {
                        'N': (Rational(6,1) + Rational(-6,1)*exp(2*pi*I*Rational(1,12)) + Rational(3,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'E1hg',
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
                        'c': '1G3hg',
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
                        'c': '2G3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Th#/clebsch_gordan/products/47/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E1hg',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': 'Ag',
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
                        'N': Rational(4,1),
                        'c': 'Tg',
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
                'a': 'E1hg',
                'b': '1G3hg',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': '1Eg',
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
                        'N': (Rational(4,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'Tg',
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
                'a': 'E1hg',
                'b': '2G3hg',
                'couplings': [
                    {
                        'c': '2Eg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(6,1),
                        'c': 'Tg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': 'Au',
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
                        'N': Rational(4,1),
                        'c': 'Tu',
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
                'a': 'E1hg',
                'b': '1G3hu',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': '1Eu',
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
                        'N': (Rational(4,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'Tu',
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
                'a': 'E1hg',
                'b': '2G3hu',
                'couplings': [
                    {
                        'c': '2Eu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(6,1),
                        'c': 'Tu',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1G3hg',
                'b': '1G3hg',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': '2Eg',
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
                        'c': 'Tg',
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
                'a': '1G3hg',
                'b': '2G3hg',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'Tg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Th#/clebsch_gordan/products/55/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1G3hg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': '1Eu',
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
                        'N': (Rational(4,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'Tu',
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
                'a': '1G3hg',
                'b': '1G3hu',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': '2Eu',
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
                        'c': 'Tu',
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
                'a': '1G3hg',
                'b': '2G3hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'Tu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Th#/clebsch_gordan/products/58/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2G3hg',
                'b': '2G3hg',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': '1Eg',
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
                        'c': 'Tg',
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
            },
            {
                'a': '2G3hg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': '2Eu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(6,1),
                        'c': 'Tu',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2G3hg',
                'b': '1G3hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'Tu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Th#/clebsch_gordan/products/61/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2G3hg',
                'b': '2G3hu',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': '1Eu',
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
                        'c': 'Tu',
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
            },
            {
                'a': 'E1hu',
                'b': 'E1hu',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': 'Ag',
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
                        'N': Rational(4,1),
                        'c': 'Tg',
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
                'a': 'E1hu',
                'b': '1G3hu',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': '1Eg',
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
                        'N': (Rational(4,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'Tg',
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
                'a': 'E1hu',
                'b': '2G3hu',
                'couplings': [
                    {
                        'c': '2Eg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/65/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(6,1),
                        'c': 'Tg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1G3hu',
                'b': '1G3hu',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': '2Eg',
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
                        'c': 'Tg',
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
                'a': '1G3hu',
                'b': '2G3hu',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Th#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'Tg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Th#/clebsch_gordan/products/67/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2G3hu',
                'b': '2G3hu',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': '1Eg',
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
                        'c': 'Tg',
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
                Rational(0,1),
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
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(0,1),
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
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(0,1)
            ]
        ],
        'classes': [
            ['E'],
            ['bE'],
            ['C3'],
            ['bC3'],
            ['C32'],
            ['bC32'],
            ['C2'],
            ['i'],
            ['bi'],
            ['S6'],
            ['bS6'],
            ['S65'],
            ['bS65'],
            ['sh']
        ],
        'rows': [['E1hg'], ['1G3hg'], ['2G3hg'], ['E1hu'], ['1G3hu'], ['2G3hu']]
    },
    'corepresentations': [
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
            'irrep': 'E1hg'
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
            'irrep': '1G3hg'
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
            'irrep': '2G3hg'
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
            'irrep': 'E1hu'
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
            'irrep': '1G3hu'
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
            'irrep': '2G3hu'
        }
    ],
    'frame': 'magnetic/Oh-Th#/frame',
    'fusion': {
        'corepresentations': ['Ag', '1Eg', '2Eg', 'Tg', 'Au', '1Eu', '2Eu', 'Tu', 'E1hg', '1G3hg', '2G3hg', 'E1hu', '1G3hu', '2G3hu'],
        'products': [
            {
                'a': 'Ag',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '1G3hg',
                'terms': [{'corepresentation': '1G3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '2G3hg',
                'terms': [{'corepresentation': '2G3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '1G3hu',
                'terms': [{'corepresentation': '1G3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '2G3hu',
                'terms': [{'corepresentation': '2G3hu', 'multiplicity': 1}]
            },
            {
                'a': '1Eg',
                'b': 'E1hg',
                'terms': [{'corepresentation': '1G3hg', 'multiplicity': 1}]
            },
            {
                'a': '1Eg',
                'b': '1G3hg',
                'terms': [{'corepresentation': '2G3hg', 'multiplicity': 1}]
            },
            {
                'a': '1Eg',
                'b': '2G3hg',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1Eg',
                'b': 'E1hu',
                'terms': [{'corepresentation': '1G3hu', 'multiplicity': 1}]
            },
            {
                'a': '1Eg',
                'b': '1G3hu',
                'terms': [{'corepresentation': '2G3hu', 'multiplicity': 1}]
            },
            {
                'a': '1Eg',
                'b': '2G3hu',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2Eg',
                'b': 'E1hg',
                'terms': [{'corepresentation': '2G3hg', 'multiplicity': 1}]
            },
            {
                'a': '2Eg',
                'b': '1G3hg',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2Eg',
                'b': '2G3hg',
                'terms': [{'corepresentation': '1G3hg', 'multiplicity': 1}]
            },
            {
                'a': '2Eg',
                'b': 'E1hu',
                'terms': [{'corepresentation': '2G3hu', 'multiplicity': 1}]
            },
            {
                'a': '2Eg',
                'b': '1G3hu',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2Eg',
                'b': '2G3hu',
                'terms': [{'corepresentation': '1G3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Tg',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': '1G3hg', 'multiplicity': 1},
                    {'corepresentation': '2G3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Tg',
                'b': '1G3hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': '1G3hg', 'multiplicity': 1},
                    {'corepresentation': '2G3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Tg',
                'b': '2G3hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': '1G3hg', 'multiplicity': 1},
                    {'corepresentation': '2G3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Tg',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': '1G3hu', 'multiplicity': 1},
                    {'corepresentation': '2G3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Tg',
                'b': '1G3hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': '1G3hu', 'multiplicity': 1},
                    {'corepresentation': '2G3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Tg',
                'b': '2G3hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': '1G3hu', 'multiplicity': 1},
                    {'corepresentation': '2G3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Au',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '1G3hg',
                'terms': [{'corepresentation': '1G3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '2G3hg',
                'terms': [{'corepresentation': '2G3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '1G3hu',
                'terms': [{'corepresentation': '1G3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '2G3hu',
                'terms': [{'corepresentation': '2G3hg', 'multiplicity': 1}]
            },
            {
                'a': '1Eu',
                'b': 'E1hg',
                'terms': [{'corepresentation': '1G3hu', 'multiplicity': 1}]
            },
            {
                'a': '1Eu',
                'b': '1G3hg',
                'terms': [{'corepresentation': '2G3hu', 'multiplicity': 1}]
            },
            {
                'a': '1Eu',
                'b': '2G3hg',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1Eu',
                'b': 'E1hu',
                'terms': [{'corepresentation': '1G3hg', 'multiplicity': 1}]
            },
            {
                'a': '1Eu',
                'b': '1G3hu',
                'terms': [{'corepresentation': '2G3hg', 'multiplicity': 1}]
            },
            {
                'a': '1Eu',
                'b': '2G3hu',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2Eu',
                'b': 'E1hg',
                'terms': [{'corepresentation': '2G3hu', 'multiplicity': 1}]
            },
            {
                'a': '2Eu',
                'b': '1G3hg',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2Eu',
                'b': '2G3hg',
                'terms': [{'corepresentation': '1G3hu', 'multiplicity': 1}]
            },
            {
                'a': '2Eu',
                'b': 'E1hu',
                'terms': [{'corepresentation': '2G3hg', 'multiplicity': 1}]
            },
            {
                'a': '2Eu',
                'b': '1G3hu',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2Eu',
                'b': '2G3hu',
                'terms': [{'corepresentation': '1G3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Tu',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': '1G3hu', 'multiplicity': 1},
                    {'corepresentation': '2G3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Tu',
                'b': '1G3hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': '1G3hu', 'multiplicity': 1},
                    {'corepresentation': '2G3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Tu',
                'b': '2G3hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': '1G3hu', 'multiplicity': 1},
                    {'corepresentation': '2G3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Tu',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': '1G3hg', 'multiplicity': 1},
                    {'corepresentation': '2G3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Tu',
                'b': '1G3hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': '1G3hg', 'multiplicity': 1},
                    {'corepresentation': '2G3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Tu',
                'b': '2G3hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': '1G3hg', 'multiplicity': 1},
                    {'corepresentation': '2G3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 1},
                    {'corepresentation': 'Tg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': '1G3hg',
                'terms': [
                    {'corepresentation': '1Eg', 'multiplicity': 1},
                    {'corepresentation': 'Tg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': '2G3hg',
                'terms': [
                    {'corepresentation': '2Eg', 'multiplicity': 1},
                    {'corepresentation': 'Tg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'Au', 'multiplicity': 1},
                    {'corepresentation': 'Tu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': '1G3hu',
                'terms': [
                    {'corepresentation': '1Eu', 'multiplicity': 1},
                    {'corepresentation': 'Tu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': '2G3hu',
                'terms': [
                    {'corepresentation': '2Eu', 'multiplicity': 1},
                    {'corepresentation': 'Tu', 'multiplicity': 1}
                ]
            },
            {
                'a': '1G3hg',
                'b': '1G3hg',
                'terms': [
                    {'corepresentation': '2Eg', 'multiplicity': 1},
                    {'corepresentation': 'Tg', 'multiplicity': 1}
                ]
            },
            {
                'a': '1G3hg',
                'b': '2G3hg',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 1},
                    {'corepresentation': 'Tg', 'multiplicity': 1}
                ]
            },
            {
                'a': '1G3hg',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': '1Eu', 'multiplicity': 1},
                    {'corepresentation': 'Tu', 'multiplicity': 1}
                ]
            },
            {
                'a': '1G3hg',
                'b': '1G3hu',
                'terms': [
                    {'corepresentation': '2Eu', 'multiplicity': 1},
                    {'corepresentation': 'Tu', 'multiplicity': 1}
                ]
            },
            {
                'a': '1G3hg',
                'b': '2G3hu',
                'terms': [
                    {'corepresentation': 'Au', 'multiplicity': 1},
                    {'corepresentation': 'Tu', 'multiplicity': 1}
                ]
            },
            {
                'a': '2G3hg',
                'b': '2G3hg',
                'terms': [
                    {'corepresentation': '1Eg', 'multiplicity': 1},
                    {'corepresentation': 'Tg', 'multiplicity': 1}
                ]
            },
            {
                'a': '2G3hg',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': '2Eu', 'multiplicity': 1},
                    {'corepresentation': 'Tu', 'multiplicity': 1}
                ]
            },
            {
                'a': '2G3hg',
                'b': '1G3hu',
                'terms': [
                    {'corepresentation': 'Au', 'multiplicity': 1},
                    {'corepresentation': 'Tu', 'multiplicity': 1}
                ]
            },
            {
                'a': '2G3hg',
                'b': '2G3hu',
                'terms': [
                    {'corepresentation': '1Eu', 'multiplicity': 1},
                    {'corepresentation': 'Tu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 1},
                    {'corepresentation': 'Tg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hu',
                'b': '1G3hu',
                'terms': [
                    {'corepresentation': '1Eg', 'multiplicity': 1},
                    {'corepresentation': 'Tg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hu',
                'b': '2G3hu',
                'terms': [
                    {'corepresentation': '2Eg', 'multiplicity': 1},
                    {'corepresentation': 'Tg', 'multiplicity': 1}
                ]
            },
            {
                'a': '1G3hu',
                'b': '1G3hu',
                'terms': [
                    {'corepresentation': '2Eg', 'multiplicity': 1},
                    {'corepresentation': 'Tg', 'multiplicity': 1}
                ]
            },
            {
                'a': '1G3hu',
                'b': '2G3hu',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 1},
                    {'corepresentation': 'Tg', 'multiplicity': 1}
                ]
            },
            {
                'a': '2G3hu',
                'b': '2G3hu',
                'terms': [
                    {'corepresentation': '1Eg', 'multiplicity': 1},
                    {'corepresentation': 'Tg', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2Oh#',
        'H': 'double/2Th#',
        'abstract_type': 'Z_2 x GL(2,3)',
        'centralizer': {'normalizer_index': 24, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/Oh-Th#',
        'gap_smallgroup_id': [96, 189],
        'hermann_mauguin': "^dm-3m'",
        'magnetic_type': 'III',
        'node': 'n36',
        'normalizer': {'index': 2, 'symbol': "2O_h1'"},
        'symbol': '2O_h(T_h)',
        'symmetry_number': 'rotation/Oh#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {
                    'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                    'degree': 6
                },
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 8},
                {
                    'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 3}],
                    'degree': 12
                }
            ],
            'real_form': 'split',
            'relation': {
                'degree': 24,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(-1,1)},
                    {'exponents': [0, 3, 0], 'value': Rational(-1,1)},
                    {'exponents': [4, 0, 0], 'value': Rational(108,1)}
                ]
            },
            'ring': 'double/2Th#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 4
                        },
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 8}
                    ],
                    'irrep': '1Eg',
                    'module': 'double/2Th#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 4
                        },
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 8}
                    ],
                    'irrep': '2Eg',
                    'module': 'double/2Th#/invariants/binary/semi_invariants/1'
                }
            ]
        },
        'molien': {'irreps': 'double/2Th#/invariants/molien/irreps', 'levels': []},
        'two_vectors': 'magnetic/Oh-Th#/invariants/two_vectors',
        'vector_pairs': 'magnetic/Oh-Th#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2Oh-Th.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E1hg',
                'operators': {
                    'terms': [{'irrep': 'A1g', 'multiplicity': 1}, {'irrep': 'T2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 1, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 0, 1, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': '1G3hg',
                'operators': {
                    'terms': [{'irrep': 'A1g', 'multiplicity': 1}, {'irrep': 'T2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 1, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 0, 1, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': '2G3hg',
                'operators': {
                    'terms': [{'irrep': 'A1g', 'multiplicity': 1}, {'irrep': 'T2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 1, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 0, 1, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E1hu',
                'operators': {
                    'terms': [{'irrep': 'A1g', 'multiplicity': 1}, {'irrep': 'T2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 1, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 0, 1, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': '1G3hu',
                'operators': {
                    'terms': [{'irrep': 'A1g', 'multiplicity': 1}, {'irrep': 'T2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 1, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 0, 1, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': '2G3hu',
                'operators': {
                    'terms': [{'irrep': 'A1g', 'multiplicity': 1}, {'irrep': 'T2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 1, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 0, 1, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'kramers': False,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [{'irrep': 'A1g', 'multiplicity': 1}, {'irrep': 'T2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 1, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 0, 1, 0, 1]}
                }
            },
            {
                'dimension': 4,
                'kramers': False,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 2},
                        {'irrep': 'Eg', 'multiplicity': 1},
                        {'irrep': 'T1g', 'multiplicity': 1},
                        {'irrep': 'T2g', 'multiplicity': 3}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 9,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 0, 4, 0, 7]},
                    'electric-toroidal': {'count': [0, 1, 0, 4, 0]},
                    'magnetic': {'count': [0, 3, 0, 6, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 2, 0, 5]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [2, 0, 2, 0, 3, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 1, 0, 3, 0, 2, 0, 2]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 3, 0, 3, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 2, 0, 3, 0, 3]}
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': 'E1hg',
            'terms': [{'irrep': 'A1g', 'multiplicity': 1}, {'irrep': 'T2g', 'multiplicity': 1}]
        },
        {
            'corepresentation': '1G3hg',
            'terms': [{'irrep': 'A1g', 'multiplicity': 1}, {'irrep': 'T2g', 'multiplicity': 1}]
        },
        {
            'corepresentation': '2G3hg',
            'terms': [{'irrep': 'A1g', 'multiplicity': 1}, {'irrep': 'T2g', 'multiplicity': 1}]
        },
        {
            'corepresentation': 'E1hu',
            'terms': [{'irrep': 'A1g', 'multiplicity': 1}, {'irrep': 'T2g', 'multiplicity': 1}]
        },
        {
            'corepresentation': '1G3hu',
            'terms': [{'irrep': 'A1g', 'multiplicity': 1}, {'irrep': 'T2g', 'multiplicity': 1}]
        },
        {
            'corepresentation': '2G3hu',
            'terms': [{'irrep': 'A1g', 'multiplicity': 1}, {'irrep': 'T2g', 'multiplicity': 1}]
        }
    ],
    'monomorphism': {
        'map': [
            0,
            1,
            14,
            15,
            18,
            19,
            22,
            23,
            26,
            27,
            16,
            17,
            20,
            21,
            24,
            25,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            48,
            49,
            62,
            63,
            66,
            67,
            70,
            71,
            74,
            75,
            64,
            65,
            68,
            69,
            72,
            73,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83
        ]
    },
    'representative': 2,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C4', 'elements': [2, 4, 6, 8, 10, 12], 'sign': -1},
        {'class': 'bC4', 'elements': [3, 5, 7, 9, 11, 13], 'sign': -1},
        {'class': 'C3', 'elements': [14, 16, 18, 20, 22, 24, 26, 28], 'sign': 1},
        {'class': 'bC3', 'elements': [15, 17, 19, 21, 23, 25, 27, 29], 'sign': 1},
        {'class': 'C23', 'elements': [30, 31, 32, 33, 34, 35], 'sign': 1},
        {
            'class': 'C26',
            'elements': [36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47],
            'sign': -1
        },
        {'class': 'i', 'elements': [48], 'sign': 1},
        {'class': 'bi', 'elements': [49], 'sign': 1},
        {'class': 'S4', 'elements': [50, 52, 54, 56, 58, 60], 'sign': -1},
        {'class': 'bS4', 'elements': [51, 53, 55, 57, 59, 61], 'sign': -1},
        {'class': 'S6', 'elements': [62, 64, 66, 68, 70, 72, 74, 76], 'sign': 1},
        {'class': 'bS6', 'elements': [63, 65, 67, 69, 71, 73, 75, 77], 'sign': 1},
        {'class': 'sh', 'elements': [78, 79, 80, 81, 82, 83], 'sign': 1},
        {
            'class': 'sd',
            'elements': [84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95],
            'sign': -1
        }
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2Oh#/spin_orbitals',
        'shells': [
            {
                'functions': ['s'],
                'l': 0,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1hg',
                                'dim': 2,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'function': 's', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'function': 's', 'twoMs': -1}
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
                                'corepresentation': 'E1hu',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'function': 'p_x', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'function': 'p_y', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'function': 'p_z', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'function': 'p_y', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'function': 'p_z', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1G3hu',
                                'dim': 2,
                                'from': {'irrep': 'G3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,48))), 'function': 'p_x', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(11,48))), 'function': 'p_y', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'function': 'p_z', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,48))), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(11,48))), 'function': 'p_y', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'function': 'p_z', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2G3hu',
                                'dim': 2,
                                'from': {'irrep': 'G3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                                                'function': 'p_x',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(13,48))), 'function': 'p_y', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'function': 'p_z', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                                                'function': 'p_x',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(13,48))), 'function': 'p_y', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'function': 'p_z', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'T1u'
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
                                'corepresentation': '1G3hg',
                                'dim': 2,
                                'from': {'irrep': 'G3hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'function': 'd_z2', 'twoMs': 1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(2,1)*exp(2*pi*I*Rational(11,48))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'function': 'd_z2', 'twoMs': -1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(2,1)*exp(2*pi*I*Rational(11,48))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2G3hg',
                                'dim': 2,
                                'from': {'irrep': 'G3hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'function': 'd_z2', 'twoMs': -1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,48)) + Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'function': 'd_z2', 'twoMs': 1},
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(5,48)) + Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'Eg'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1hg',
                                'dim': 2,
                                'from': {'irrep': 'E5hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'function': 'd_xy', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'function': 'd_yz', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'function': 'd_xy', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1G3hg',
                                'dim': 2,
                                'from': {'irrep': 'G3hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'function': 'd_xy', 'twoMs': 1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                                                'function': 'd_yz',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                                                'function': 'd_zx',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'function': 'd_xy', 'twoMs': -1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                                                'function': 'd_yz',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                                                'function': 'd_zx',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2G3hg',
                                'dim': 2,
                                'from': {'irrep': 'G3hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'function': 'd_xy', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,48))), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,48))), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'function': 'd_xy', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,48))), 'function': 'd_yz', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,48))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'T2g'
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
                                'corepresentation': 'E1hu',
                                'dim': 2,
                                'from': {'irrep': 'E5hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                                                'function': 'f_xyz',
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
                                'corepresentation': 'E1hu',
                                'dim': 2,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-4,1)*exp(2*pi*I*Rational(5,16))), 'function': 'f_z3', 'twoMs': 1},
                                            {'e': (Rational(3,1)*exp(2*pi*I*Rational(5,16))), 'function': 'f_xz2', 'twoMs': -1},
                                            {
                                                'e': (Rational(-3,1)*exp(2*pi*I*Rational(1,16))),
                                                'function': 'f_yz2',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-5,1)*exp(2*pi*I*Rational(5,16))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-5,1)*exp(2*pi*I*Rational(1,16))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(4,1)*exp(2*pi*I*Rational(5,16))), 'function': 'f_z3', 'twoMs': -1},
                                            {'e': (Rational(3,1)*exp(2*pi*I*Rational(5,16))), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': (Rational(3,1)*exp(2*pi*I*Rational(1,16))), 'function': 'f_yz2', 'twoMs': 1},
                                            {
                                                'e': (Rational(-5,1)*exp(2*pi*I*Rational(5,16))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(5,1)*exp(2*pi*I*Rational(1,16))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1G3hu',
                                'dim': 2,
                                'from': {'irrep': 'G3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-4,1)*exp(2*pi*I*Rational(5,16))), 'function': 'f_z3', 'twoMs': 1},
                                            {
                                                'e': (Rational(-3,1)*exp(2*pi*I*Rational(7,48))),
                                                'function': 'f_xz2',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(3,1)*exp(2*pi*I*Rational(11,48))),
                                                'function': 'f_yz2',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(5,1)*exp(2*pi*I*Rational(7,48))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(5,1)*exp(2*pi*I*Rational(11,48))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(4,1)*exp(2*pi*I*Rational(5,16))), 'function': 'f_z3', 'twoMs': -1},
                                            {'e': (Rational(-3,1)*exp(2*pi*I*Rational(7,48))), 'function': 'f_xz2', 'twoMs': 1},
                                            {
                                                'e': (Rational(-3,1)*exp(2*pi*I*Rational(11,48))),
                                                'function': 'f_yz2',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(5,1)*exp(2*pi*I*Rational(7,48))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-5,1)*exp(2*pi*I*Rational(11,48))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2G3hu',
                                'dim': 2,
                                'from': {'irrep': 'G3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(4,1)*exp(2*pi*I*Rational(3,16))), 'function': 'f_z3', 'twoMs': -1},
                                            {
                                                'e': (Rational(3,1)*exp(2*pi*I*Rational(1,48)) + Rational(-3,1)*exp(2*pi*I*Rational(9,48))),
                                                'function': 'f_xz2',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(3,1)*exp(2*pi*I*Rational(13,48))), 'function': 'f_yz2', 'twoMs': 1},
                                            {
                                                'e': (Rational(-5,1)*exp(2*pi*I*Rational(1,48)) + Rational(5,1)*exp(2*pi*I*Rational(9,48))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(5,1)*exp(2*pi*I*Rational(13,48))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(4,1)*exp(2*pi*I*Rational(3,16))), 'function': 'f_z3', 'twoMs': 1},
                                            {
                                                'e': (Rational(-3,1)*exp(2*pi*I*Rational(1,48)) + Rational(3,1)*exp(2*pi*I*Rational(9,48))),
                                                'function': 'f_xz2',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(3,1)*exp(2*pi*I*Rational(13,48))),
                                                'function': 'f_yz2',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(5,1)*exp(2*pi*I*Rational(1,48)) + Rational(-5,1)*exp(2*pi*I*Rational(9,48))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(5,1)*exp(2*pi*I*Rational(13,48))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'T1u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1hu',
                                'dim': 2,
                                'from': {'irrep': 'E5hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'function': 'f_xz2', 'twoMs': -1},
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                                                'function': 'f_yz2',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-4,1)*exp(2*pi*I*Rational(1,16))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'function': 'f_yz2', 'twoMs': 1},
                                            {
                                                'e': (Rational(4,1)*exp(2*pi*I*Rational(1,16))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1G3hu',
                                'dim': 2,
                                'from': {'irrep': 'G3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                                                'function': 'f_xz2',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                                                'function': 'f_yz2',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(4,1)*exp(2*pi*I*Rational(1,16))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                                                'function': 'f_xz2',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                                                'function': 'f_yz2',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-4,1)*exp(2*pi*I*Rational(1,16))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2G3hu',
                                'dim': 2,
                                'from': {'irrep': 'G3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,48))), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,48))), 'function': 'f_yz2', 'twoMs': 1},
                                            {
                                                'e': (Rational(4,1)*exp(2*pi*I*Rational(7,16))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(5,48))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,48))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,48))),
                                                'function': 'f_xz2',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,48))), 'function': 'f_yz2', 'twoMs': -1},
                                            {
                                                'e': (Rational(4,1)*exp(2*pi*I*Rational(7,16))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,48))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,48))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'T2u'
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
                    'corepresentation': 'E1hg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E1hg',
            'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1hg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E5hg',
            'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(2,1),
                    'copy': 1,
                    'corepresentation': '1G3hg',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'i': 2},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 4}
                            ]
                        },
                        {
                            'mu': 2,
                            'terms': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'i': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'i': 3}
                            ]
                        }
                    ]
                },
                {
                    'N': Rational(2,1),
                    'copy': 1,
                    'corepresentation': '2G3hg',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 3}
                            ]
                        },
                        {
                            'mu': 2,
                            'terms': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 4}
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'G3hg',
            'terms': [
                {'corepresentation': '1G3hg', 'multiplicity': 1},
                {'corepresentation': '2G3hg', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1hu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E1hu',
            'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1hu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E5hu',
            'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(2,1),
                    'copy': 1,
                    'corepresentation': '1G3hu',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'i': 2},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'i': 4}
                            ]
                        },
                        {
                            'mu': 2,
                            'terms': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'i': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'i': 3}
                            ]
                        }
                    ]
                },
                {
                    'N': Rational(2,1),
                    'copy': 1,
                    'corepresentation': '2G3hu',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 3}
                            ]
                        },
                        {
                            'mu': 2,
                            'terms': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 4}
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'G3hu',
            'terms': [
                {'corepresentation': '1G3hu', 'multiplicity': 1},
                {'corepresentation': '2G3hu', 'multiplicity': 1}
            ]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 66,
            'blocks': [
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -3},
                                {
                                    'e': (Rational(-2,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(2,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -1
                                },
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 3}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(2,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -1
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 3}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -3},
                                {
                                    'e': (Rational(2,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'q': [5, 1], 'twoM': -3}, {'q': [-1, 1], 'twoM': 5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': -5}, {'q': [-5, 1], 'twoM': 3}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -3},
                                {
                                    'e': (Rational(-4,1)*exp(2*pi*I*Rational(7,48)) + Rational(2,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 1
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 5}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -5},
                                {
                                    'e': (Rational(-4,1)*exp(2*pi*I*Rational(7,48)) + Rational(2,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -1
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 3}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -5},
                                {
                                    'e': (Rational(-4,1)*exp(2*pi*I*Rational(1,48)) + Rational(2,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -1
                                },
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 3}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -3},
                                {
                                    'e': (Rational(4,1)*exp(2*pi*I*Rational(1,48)) + Rational(-2,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 1
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 5}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': -7}, {'q': [7, 1], 'twoM': 1}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [7, 1], 'twoM': -1}, {'q': [1, 1], 'twoM': 7}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': -3}, {'q': [-1, 1], 'twoM': 5}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': -5}, {'q': [-1, 1], 'twoM': 3}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -7},
                                {
                                    'e': (Rational(-3,1)*exp(2*pi*I*Rational(3,48)) + Rational(6,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -3
                                },
                                {'e': (Rational(-5,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 1},
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(2,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 5
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-2,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -5
                                },
                                {'e': (Rational(5,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -1},
                                {
                                    'e': (Rational(3,1)*exp(2*pi*I*Rational(3,48)) + Rational(-6,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 3
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 7}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(5,48)) + Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -5
                                },
                                {'e': (Rational(-5,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -1},
                                {
                                    'e': (Rational(3,1)*exp(2*pi*I*Rational(5,48)) + Rational(3,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 3
                                },
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 7}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -7},
                                {
                                    'e': (Rational(3,1)*exp(2*pi*I*Rational(5,48)) + Rational(3,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -3
                                },
                                {'e': (Rational(-5,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 1},
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(5,48)) + Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': -7}, {'q': [14, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': 9}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': -9}, {'q': [14, 1], 'twoM': -1}, {'q': [1, 1], 'twoM': 7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(5,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -7},
                                {'e': (Rational(-14,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 1},
                                {
                                    'e': (Rational(-8,1)*exp(2*pi*I*Rational(3,48)) + Rational(16,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 5
                                },
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 9}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -9},
                                {
                                    'e': (Rational(-8,1)*exp(2*pi*I*Rational(3,48)) + Rational(16,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -5
                                },
                                {'e': (Rational(-14,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -1},
                                {'e': (Rational(5,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 7}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(3,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -7},
                                {
                                    'e': (Rational(8,1)*exp(2*pi*I*Rational(3,48)) + Rational(-16,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -3
                                },
                                {'e': (Rational(6,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 9}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -9},
                                {'e': (Rational(6,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -1},
                                {
                                    'e': (Rational(8,1)*exp(2*pi*I*Rational(3,48)) + Rational(-16,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 3
                                },
                                {'e': (Rational(3,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 7}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -9},
                                {
                                    'e': (Rational(-8,1)*exp(2*pi*I*Rational(5,48)) + Rational(-8,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -5
                                },
                                {'e': (Rational(14,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -1},
                                {'e': (Rational(-5,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 7}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(5,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -7},
                                {'e': (Rational(-14,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 1},
                                {
                                    'e': (Rational(8,1)*exp(2*pi*I*Rational(5,48)) + Rational(8,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 5
                                },
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 9}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -9},
                                {'e': (Rational(6,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -1},
                                {
                                    'e': (Rational(-8,1)*exp(2*pi*I*Rational(5,48)) + Rational(-8,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 3
                                },
                                {'e': (Rational(3,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 7}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-3,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -7},
                                {
                                    'e': (Rational(8,1)*exp(2*pi*I*Rational(5,48)) + Rational(8,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -3
                                },
                                {'e': (Rational(-6,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 9}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'q': [5, 1], 'twoM': -7}, {'q': [-6, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': 9}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': -9}, {'q': [-6, 1], 'twoM': -1}, {'q': [5, 1], 'twoM': 7}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'q': [1, 1], 'twoM': -11},
                                {'q': [-22, 1], 'twoM': -3},
                                {'q': [-11, 1], 'twoM': 5}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [11, 1], 'twoM': -5}, {'q': [22, 1], 'twoM': 3}, {'q': [-1, 1], 'twoM': 11}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-2,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(-10,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -7},
                                {'e': (Rational(-42,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 1},
                                {
                                    'e': (Rational(15,1)*exp(2*pi*I*Rational(3,48)) + Rational(-30,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 5
                                },
                                {'e': (Rational(4,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 9}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-4,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -9},
                                {
                                    'e': (Rational(-15,1)*exp(2*pi*I*Rational(3,48)) + Rational(30,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -5
                                },
                                {'e': (Rational(42,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -1},
                                {'e': (Rational(10,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 7},
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(2,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 11
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -11},
                                {
                                    'e': (Rational(2,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -7
                                },
                                {'e': (Rational(-26,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -3},
                                {
                                    'e': (Rational(-28,1)*exp(2*pi*I*Rational(7,48)) + Rational(14,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 1
                                },
                                {'e': (Rational(11,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 5},
                                {
                                    'e': (Rational(-6,1)*exp(2*pi*I*Rational(7,48)) + Rational(3,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 9
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(6,1)*exp(2*pi*I*Rational(7,48)) + Rational(-3,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -9
                                },
                                {'e': (Rational(-11,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -5},
                                {
                                    'e': (Rational(28,1)*exp(2*pi*I*Rational(7,48)) + Rational(-14,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -1
                                },
                                {'e': (Rational(26,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 3},
                                {
                                    'e': (Rational(-2,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 7
                                },
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 11}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-4,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -9},
                                {
                                    'e': (Rational(15,1)*exp(2*pi*I*Rational(5,48)) + Rational(15,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -5
                                },
                                {'e': (Rational(42,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -1},
                                {'e': (Rational(10,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 7},
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(5,48)) + Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 11
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(5,48)) + Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(10,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -7},
                                {'e': (Rational(42,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 1},
                                {
                                    'e': (Rational(15,1)*exp(2*pi*I*Rational(5,48)) + Rational(15,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 5
                                },
                                {'e': (Rational(-4,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 9}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(6,1)*exp(2*pi*I*Rational(1,48)) + Rational(-3,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -9
                                },
                                {'e': (Rational(11,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -5},
                                {
                                    'e': (Rational(28,1)*exp(2*pi*I*Rational(1,48)) + Rational(-14,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -1
                                },
                                {'e': (Rational(-26,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 3},
                                {
                                    'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 7
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 11}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -11},
                                {
                                    'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -7
                                },
                                {'e': (Rational(-26,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -3},
                                {
                                    'e': (Rational(28,1)*exp(2*pi*I*Rational(1,48)) + Rational(-14,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 1
                                },
                                {'e': (Rational(11,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 5},
                                {
                                    'e': (Rational(6,1)*exp(2*pi*I*Rational(1,48)) + Rational(-3,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 9
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'q': [1, 1], 'twoM': -7}, {'q': [-2, 1], 'twoM': 1}, {'q': [1, 1], 'twoM': 9}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 1
                        },
                        {
                            'components': [{'q': [1, 1], 'twoM': -9}, {'q': [-2, 1], 'twoM': -1}, {'q': [1, 1], 'twoM': 7}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'q': [13, 1], 'twoM': -11},
                                {'q': [-143, 1], 'twoM': 5},
                                {'q': [2, 1], 'twoM': 13}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'q': [2, 1], 'twoM': -13},
                                {'q': [-143, 1], 'twoM': -5},
                                {'q': [13, 1], 'twoM': 11}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'q': [3, 1], 'twoM': -11},
                                {'q': [57, 1], 'twoM': -3},
                                {'q': [5, 1], 'twoM': 5},
                                {'q': [-1, 1], 'twoM': 13}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'q': [1, 1], 'twoM': -13},
                                {'q': [-5, 1], 'twoM': -5},
                                {'q': [-57, 1], 'twoM': 3},
                                {'q': [-3, 1], 'twoM': 11}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-2,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -11},
                                {
                                    'e': (Rational(22,1)*exp(2*pi*I*Rational(7,48)) + Rational(-11,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -7
                                },
                                {'e': (Rational(33,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -3},
                                {
                                    'e': (Rational(44,1)*exp(2*pi*I*Rational(7,48)) + Rational(-22,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 1
                                },
                                {
                                    'e': (Rational(-2,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 9
                                },
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 13}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -13},
                                {
                                    'e': (Rational(-2,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -9
                                },
                                {
                                    'e': (Rational(44,1)*exp(2*pi*I*Rational(7,48)) + Rational(-22,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -1
                                },
                                {'e': (Rational(33,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 3},
                                {
                                    'e': (Rational(22,1)*exp(2*pi*I*Rational(7,48)) + Rational(-11,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 7
                                },
                                {'e': (Rational(-2,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 11}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-5,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -11},
                                {
                                    'e': (Rational(20,1)*exp(2*pi*I*Rational(7,48)) + Rational(-10,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -7
                                },
                                {'e': (Rational(9,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -3},
                                {
                                    'e': (Rational(-72,1)*exp(2*pi*I*Rational(7,48)) + Rational(36,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 1
                                },
                                {'e': (Rational(-35,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 5},
                                {
                                    'e': (Rational(-12,1)*exp(2*pi*I*Rational(7,48)) + Rational(6,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 9
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 13}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -13},
                                {
                                    'e': (Rational(-12,1)*exp(2*pi*I*Rational(7,48)) + Rational(6,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -9
                                },
                                {'e': (Rational(-35,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -5},
                                {
                                    'e': (Rational(-72,1)*exp(2*pi*I*Rational(7,48)) + Rational(36,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -1
                                },
                                {'e': (Rational(9,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 3},
                                {
                                    'e': (Rational(20,1)*exp(2*pi*I*Rational(7,48)) + Rational(-10,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 7
                                },
                                {'e': (Rational(-5,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 11}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -13},
                                {
                                    'e': (Rational(2,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -9
                                },
                                {
                                    'e': (Rational(-44,1)*exp(2*pi*I*Rational(1,48)) + Rational(22,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -1
                                },
                                {'e': (Rational(33,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 3},
                                {
                                    'e': (Rational(-22,1)*exp(2*pi*I*Rational(1,48)) + Rational(11,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 7
                                },
                                {'e': (Rational(-2,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 11}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(2,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -11},
                                {
                                    'e': (Rational(22,1)*exp(2*pi*I*Rational(1,48)) + Rational(-11,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -7
                                },
                                {'e': (Rational(-33,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -3},
                                {
                                    'e': (Rational(44,1)*exp(2*pi*I*Rational(1,48)) + Rational(-22,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 1
                                },
                                {
                                    'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 9
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 13}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -13},
                                {
                                    'e': (Rational(-12,1)*exp(2*pi*I*Rational(1,48)) + Rational(6,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -9
                                },
                                {'e': (Rational(35,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -5},
                                {
                                    'e': (Rational(-72,1)*exp(2*pi*I*Rational(1,48)) + Rational(36,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -1
                                },
                                {'e': (Rational(-9,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 3},
                                {
                                    'e': (Rational(20,1)*exp(2*pi*I*Rational(1,48)) + Rational(-10,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 7
                                },
                                {'e': (Rational(5,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 11}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-5,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -11},
                                {
                                    'e': (Rational(-20,1)*exp(2*pi*I*Rational(1,48)) + Rational(10,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -7
                                },
                                {'e': (Rational(9,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -3},
                                {
                                    'e': (Rational(72,1)*exp(2*pi*I*Rational(1,48)) + Rational(-36,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 1
                                },
                                {'e': (Rational(-35,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 5},
                                {
                                    'e': (Rational(12,1)*exp(2*pi*I*Rational(1,48)) + Rational(-6,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 9
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 13}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'q': [1, 1], 'twoM': -15},
                                {'q': [21, 1], 'twoM': -7},
                                {'q': [99, 1], 'twoM': 1},
                                {'q': [7, 1], 'twoM': 9}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'q': [7, 1], 'twoM': -9},
                                {'q': [99, 1], 'twoM': -1},
                                {'q': [21, 1], 'twoM': 7},
                                {'q': [1, 1], 'twoM': 15}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'q': [1, 1], 'twoM': -11},
                                {'q': [13, 1], 'twoM': -3},
                                {'q': [-13, 1], 'twoM': 5},
                                {'q': [-1, 1], 'twoM': 13}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'q': [1, 1], 'twoM': -13},
                                {'q': [13, 1], 'twoM': -5},
                                {'q': [-13, 1], 'twoM': 3},
                                {'q': [-1, 1], 'twoM': 11}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -15},
                                {
                                    'e': (Rational(-56,1)*exp(2*pi*I*Rational(3,48)) + Rational(112,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(273,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -7},
                                {'e': (Rational(-429,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 1},
                                {'e': (Rational(91,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 9},
                                {
                                    'e': (Rational(-8,1)*exp(2*pi*I*Rational(3,48)) + Rational(16,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 13
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(8,1)*exp(2*pi*I*Rational(3,48)) + Rational(-16,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -13
                                },
                                {'e': (Rational(-91,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -9},
                                {'e': (Rational(429,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -1},
                                {'e': (Rational(-273,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 7},
                                {
                                    'e': (Rational(56,1)*exp(2*pi*I*Rational(3,48)) + Rational(-112,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 11
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 15}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(11,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -15},
                                {
                                    'e': (Rational(-40,1)*exp(2*pi*I*Rational(3,48)) + Rational(80,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(-645,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -7},
                                {'e': (Rational(-495,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 1},
                                {
                                    'e': (Rational(-704,1)*exp(2*pi*I*Rational(3,48)) + Rational(1408,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 5
                                },
                                {'e': (Rational(425,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 9},
                                {
                                    'e': (Rational(40,1)*exp(2*pi*I*Rational(3,48)) + Rational(-80,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 13
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-40,1)*exp(2*pi*I*Rational(3,48)) + Rational(80,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -13
                                },
                                {'e': (Rational(-425,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -9},
                                {
                                    'e': (Rational(704,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1408,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -5
                                },
                                {'e': (Rational(495,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -1},
                                {'e': (Rational(645,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 7},
                                {
                                    'e': (Rational(40,1)*exp(2*pi*I*Rational(3,48)) + Rational(-80,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 11
                                },
                                {'e': (Rational(-11,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 15}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -15},
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-2,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(-3,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -7},
                                {
                                    'e': (Rational(-51,1)*exp(2*pi*I*Rational(3,48)) + Rational(102,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -3
                                },
                                {'e': (Rational(-45,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 1},
                                {
                                    'e': (Rational(-13,1)*exp(2*pi*I*Rational(3,48)) + Rational(26,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 5
                                },
                                {'e': (Rational(-17,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 9},
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(2,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 13
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-2,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -13
                                },
                                {'e': (Rational(17,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -9},
                                {
                                    'e': (Rational(13,1)*exp(2*pi*I*Rational(3,48)) + Rational(-26,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -5
                                },
                                {'e': (Rational(45,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -1},
                                {
                                    'e': (Rational(51,1)*exp(2*pi*I*Rational(3,48)) + Rational(-102,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 3
                                },
                                {'e': (Rational(3,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 7},
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(2,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 11
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 15}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(8,1)*exp(2*pi*I*Rational(5,48)) + Rational(8,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -13
                                },
                                {'e': (Rational(91,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -9},
                                {'e': (Rational(-429,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -1},
                                {'e': (Rational(273,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 7},
                                {
                                    'e': (Rational(56,1)*exp(2*pi*I*Rational(5,48)) + Rational(56,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 11
                                },
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 15}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -15},
                                {
                                    'e': (Rational(56,1)*exp(2*pi*I*Rational(5,48)) + Rational(56,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(273,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -7},
                                {'e': (Rational(-429,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 1},
                                {'e': (Rational(91,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 9},
                                {
                                    'e': (Rational(8,1)*exp(2*pi*I*Rational(5,48)) + Rational(8,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 13
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(40,1)*exp(2*pi*I*Rational(5,48)) + Rational(40,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -13
                                },
                                {'e': (Rational(-425,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -9},
                                {
                                    'e': (Rational(-704,1)*exp(2*pi*I*Rational(5,48)) + Rational(-704,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -5
                                },
                                {'e': (Rational(495,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -1},
                                {'e': (Rational(645,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 7},
                                {
                                    'e': (Rational(-40,1)*exp(2*pi*I*Rational(5,48)) + Rational(-40,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 11
                                },
                                {'e': (Rational(-11,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 15}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-11,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -15},
                                {
                                    'e': (Rational(-40,1)*exp(2*pi*I*Rational(5,48)) + Rational(-40,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(645,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -7},
                                {'e': (Rational(495,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 1},
                                {
                                    'e': (Rational(-704,1)*exp(2*pi*I*Rational(5,48)) + Rational(-704,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 5
                                },
                                {'e': (Rational(-425,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 9},
                                {
                                    'e': (Rational(40,1)*exp(2*pi*I*Rational(5,48)) + Rational(40,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 13
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(5,48)) + Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -13
                                },
                                {'e': (Rational(-17,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -9},
                                {
                                    'e': (Rational(13,1)*exp(2*pi*I*Rational(5,48)) + Rational(13,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -5
                                },
                                {'e': (Rational(-45,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -1},
                                {
                                    'e': (Rational(51,1)*exp(2*pi*I*Rational(5,48)) + Rational(51,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 3
                                },
                                {'e': (Rational(-3,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 7},
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,48)) + Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 11
                                },
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 15}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -15},
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,48)) + Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(-3,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -7},
                                {
                                    'e': (Rational(51,1)*exp(2*pi*I*Rational(5,48)) + Rational(51,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -3
                                },
                                {'e': (Rational(-45,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 1},
                                {
                                    'e': (Rational(13,1)*exp(2*pi*I*Rational(5,48)) + Rational(13,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 5
                                },
                                {'e': (Rational(-17,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 9},
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(5,48)) + Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 13
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'q': [51, 1], 'twoM': -15},
                                {'q': [4862, 1], 'twoM': 1},
                                {'q': [952, 1], 'twoM': 9},
                                {'q': [23, 1], 'twoM': 17}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'q': [23, 1], 'twoM': -17},
                                {'q': [952, 1], 'twoM': -9},
                                {'q': [4862, 1], 'twoM': -1},
                                {'q': [51, 1], 'twoM': 15}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'q': [7, 1], 'twoM': -15},
                                {'q': [-212, 1], 'twoM': -7},
                                {'q': [-110, 1], 'twoM': 1},
                                {'q': [60, 1], 'twoM': 9},
                                {'q': [-1, 1], 'twoM': 17}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'q': [1, 1], 'twoM': -17},
                                {'q': [-60, 1], 'twoM': -9},
                                {'q': [110, 1], 'twoM': -1},
                                {'q': [212, 1], 'twoM': 7},
                                {'q': [-7, 1], 'twoM': 15}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'q': [5, 1], 'twoM': -11},
                                {'q': [-11, 1], 'twoM': -3},
                                {'q': [7, 1], 'twoM': 5},
                                {'q': [-1, 1], 'twoM': 13}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'q': [1, 1], 'twoM': -13},
                                {'q': [-7, 1], 'twoM': -5},
                                {'q': [11, 1], 'twoM': 3},
                                {'q': [-5, 1], 'twoM': 11}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -15},
                                {
                                    'e': (Rational(-64,1)*exp(2*pi*I*Rational(3,48)) + Rational(128,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(364,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -7},
                                {'e': (Rational(-858,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 1},
                                {'e': (Rational(364,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 9},
                                {
                                    'e': (Rational(-64,1)*exp(2*pi*I*Rational(3,48)) + Rational(128,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 13
                                },
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 17}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -17},
                                {
                                    'e': (Rational(-64,1)*exp(2*pi*I*Rational(3,48)) + Rational(128,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -13
                                },
                                {'e': (Rational(364,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -9},
                                {'e': (Rational(-858,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -1},
                                {'e': (Rational(364,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 7},
                                {
                                    'e': (Rational(-64,1)*exp(2*pi*I*Rational(3,48)) + Rational(128,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 11
                                },
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 15}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(229,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -15},
                                {
                                    'e': (Rational(320,1)*exp(2*pi*I*Rational(3,48)) + Rational(-640,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(988,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -7},
                                {'e': (Rational(-4290,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 1},
                                {
                                    'e': (Rational(-4992,1)*exp(2*pi*I*Rational(3,48)) + Rational(9984,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 5
                                },
                                {'e': (Rational(-1700,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 9},
                                {
                                    'e': (Rational(-64,1)*exp(2*pi*I*Rational(3,48)) + Rational(128,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 13
                                },
                                {'e': (Rational(37,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 17}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(37,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -17},
                                {
                                    'e': (Rational(-64,1)*exp(2*pi*I*Rational(3,48)) + Rational(128,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -13
                                },
                                {'e': (Rational(-1700,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -9},
                                {
                                    'e': (Rational(-4992,1)*exp(2*pi*I*Rational(3,48)) + Rational(9984,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -5
                                },
                                {'e': (Rational(-4290,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -1},
                                {'e': (Rational(988,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 7},
                                {
                                    'e': (Rational(320,1)*exp(2*pi*I*Rational(3,48)) + Rational(-640,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 11
                                },
                                {'e': (Rational(229,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 15}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(6,1)*exp(2*pi*I*Rational(7,48)) + Rational(-3,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -15
                                },
                                {'e': (Rational(-20,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -11},
                                {
                                    'e': (Rational(112,1)*exp(2*pi*I*Rational(7,48)) + Rational(-56,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -7
                                },
                                {'e': (Rational(-340,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -3},
                                {
                                    'e': (Rational(140,1)*exp(2*pi*I*Rational(7,48)) + Rational(-70,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 1
                                },
                                {'e': (Rational(-28,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 5},
                                {'e': (Rational(4,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 13},
                                {
                                    'e': (Rational(-2,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 17
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-2,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -17
                                },
                                {'e': (Rational(4,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -13},
                                {'e': (Rational(-28,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -5},
                                {
                                    'e': (Rational(140,1)*exp(2*pi*I*Rational(7,48)) + Rational(-70,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -1
                                },
                                {'e': (Rational(-340,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 3},
                                {
                                    'e': (Rational(112,1)*exp(2*pi*I*Rational(7,48)) + Rational(-56,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 7
                                },
                                {'e': (Rational(-20,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 11},
                                {
                                    'e': (Rational(6,1)*exp(2*pi*I*Rational(7,48)) + Rational(-3,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 15
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -17},
                                {
                                    'e': (Rational(-64,1)*exp(2*pi*I*Rational(5,48)) + Rational(-64,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -13
                                },
                                {'e': (Rational(-364,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -9},
                                {'e': (Rational(858,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -1},
                                {'e': (Rational(-364,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 7},
                                {
                                    'e': (Rational(-64,1)*exp(2*pi*I*Rational(5,48)) + Rational(-64,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 11
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 15}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -15},
                                {
                                    'e': (Rational(64,1)*exp(2*pi*I*Rational(5,48)) + Rational(64,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(364,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -7},
                                {'e': (Rational(-858,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 1},
                                {'e': (Rational(364,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 9},
                                {
                                    'e': (Rational(64,1)*exp(2*pi*I*Rational(5,48)) + Rational(64,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 13
                                },
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 17}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-37,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -17},
                                {
                                    'e': (Rational(-64,1)*exp(2*pi*I*Rational(5,48)) + Rational(-64,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -13
                                },
                                {'e': (Rational(1700,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -9},
                                {
                                    'e': (Rational(-4992,1)*exp(2*pi*I*Rational(5,48)) + Rational(-4992,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -5
                                },
                                {'e': (Rational(4290,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -1},
                                {'e': (Rational(-988,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 7},
                                {
                                    'e': (Rational(320,1)*exp(2*pi*I*Rational(5,48)) + Rational(320,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 11
                                },
                                {'e': (Rational(-229,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 15}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(229,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -15},
                                {
                                    'e': (Rational(-320,1)*exp(2*pi*I*Rational(5,48)) + Rational(-320,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(988,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -7},
                                {'e': (Rational(-4290,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 1},
                                {
                                    'e': (Rational(4992,1)*exp(2*pi*I*Rational(5,48)) + Rational(4992,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 5
                                },
                                {'e': (Rational(-1700,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 9},
                                {
                                    'e': (Rational(64,1)*exp(2*pi*I*Rational(5,48)) + Rational(64,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 13
                                },
                                {'e': (Rational(37,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 17}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(2,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -17
                                },
                                {'e': (Rational(4,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -13},
                                {'e': (Rational(-28,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -5},
                                {
                                    'e': (Rational(-140,1)*exp(2*pi*I*Rational(1,48)) + Rational(70,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -1
                                },
                                {'e': (Rational(-340,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 3},
                                {
                                    'e': (Rational(-112,1)*exp(2*pi*I*Rational(1,48)) + Rational(56,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 7
                                },
                                {'e': (Rational(-20,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 11},
                                {
                                    'e': (Rational(-6,1)*exp(2*pi*I*Rational(1,48)) + Rational(3,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 15
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(6,1)*exp(2*pi*I*Rational(1,48)) + Rational(-3,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -15
                                },
                                {'e': (Rational(20,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -11},
                                {
                                    'e': (Rational(112,1)*exp(2*pi*I*Rational(1,48)) + Rational(-56,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -7
                                },
                                {'e': (Rational(340,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -3},
                                {
                                    'e': (Rational(140,1)*exp(2*pi*I*Rational(1,48)) + Rational(-70,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 1
                                },
                                {'e': (Rational(28,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 5},
                                {'e': (Rational(-4,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 13},
                                {
                                    'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 17
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'q': [39, 1], 'twoM': -15},
                                {'q': [-442, 1], 'twoM': 1},
                                {'q': [408, 1], 'twoM': 9},
                                {'q': [-5, 1], 'twoM': 17}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'q': [5, 1], 'twoM': -17},
                                {'q': [-408, 1], 'twoM': -9},
                                {'q': [442, 1], 'twoM': -1},
                                {'q': [-39, 1], 'twoM': 15}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'q': [15, 1], 'twoM': -15},
                                {'q': [348, 1], 'twoM': -7},
                                {'q': [-286, 1], 'twoM': 1},
                                {'q': [-84, 1], 'twoM': 9},
                                {'q': [7, 1], 'twoM': 17}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'q': [7, 1], 'twoM': -17},
                                {'q': [-84, 1], 'twoM': -9},
                                {'q': [-286, 1], 'twoM': -1},
                                {'q': [348, 1], 'twoM': 7},
                                {'q': [15, 1], 'twoM': 15}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'q': [1, 1], 'twoM': -19},
                                {'q': [-342, 1], 'twoM': -3},
                                {'q': [-152, 1], 'twoM': 5},
                                {'q': [-19, 1], 'twoM': 13}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'q': [19, 1], 'twoM': -13},
                                {'q': [152, 1], 'twoM': -5},
                                {'q': [342, 1], 'twoM': 3},
                                {'q': [-1, 1], 'twoM': 19}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'q': [1, 1], 'twoM': -19},
                                {'q': [-140, 1], 'twoM': -11},
                                {'q': [78, 1], 'twoM': -3},
                                {'q': [-572, 1], 'twoM': 5},
                                {'q': [121, 1], 'twoM': 13}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'q': [121, 1], 'twoM': -13},
                                {'q': [-572, 1], 'twoM': -5},
                                {'q': [78, 1], 'twoM': 3},
                                {'q': [-140, 1], 'twoM': 11},
                                {'q': [1, 1], 'twoM': 19}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(4,1)*exp(2*pi*I*Rational(3,48)) + Rational(-8,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -19
                                },
                                {'e': (Rational(-225,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -15},
                                {
                                    'e': (Rational(816,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1632,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(1428,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -7},
                                {'e': (Rational(-4862,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 1},
                                {'e': (Rational(612,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 9},
                                {
                                    'e': (Rational(204,1)*exp(2*pi*I*Rational(3,48)) + Rational(-408,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 13
                                },
                                {'e': (Rational(-25,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 17}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(25,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -17},
                                {
                                    'e': (Rational(-204,1)*exp(2*pi*I*Rational(3,48)) + Rational(408,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -13
                                },
                                {'e': (Rational(-612,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -9},
                                {'e': (Rational(4862,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -1},
                                {'e': (Rational(-1428,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 7},
                                {
                                    'e': (Rational(-816,1)*exp(2*pi*I*Rational(3,48)) + Rational(1632,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 11
                                },
                                {'e': (Rational(225,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 15},
                                {
                                    'e': (Rational(-4,1)*exp(2*pi*I*Rational(3,48)) + Rational(8,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 19
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(13,1)*exp(2*pi*I*Rational(3,48)) + Rational(-26,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -19
                                },
                                {'e': (Rational(-12,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -15},
                                {
                                    'e': (Rational(-362,1)*exp(2*pi*I*Rational(3,48)) + Rational(724,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(-3990,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -7},
                                {'e': (Rational(-6006,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 1},
                                {
                                    'e': (Rational(3562,1)*exp(2*pi*I*Rational(3,48)) + Rational(-7124,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 5
                                },
                                {'e': (Rational(-66,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 9},
                                {
                                    'e': (Rational(115,1)*exp(2*pi*I*Rational(3,48)) + Rational(-230,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 13
                                },
                                {'e': (Rational(90,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 17}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-90,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -17},
                                {
                                    'e': (Rational(-115,1)*exp(2*pi*I*Rational(3,48)) + Rational(230,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -13
                                },
                                {'e': (Rational(66,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -9},
                                {
                                    'e': (Rational(-3562,1)*exp(2*pi*I*Rational(3,48)) + Rational(7124,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -5
                                },
                                {'e': (Rational(6006,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -1},
                                {'e': (Rational(3990,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 7},
                                {
                                    'e': (Rational(362,1)*exp(2*pi*I*Rational(3,48)) + Rational(-724,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 11
                                },
                                {'e': (Rational(12,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 15},
                                {
                                    'e': (Rational(-13,1)*exp(2*pi*I*Rational(3,48)) + Rational(26,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 19
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -19},
                                {
                                    'e': (Rational(10,1)*exp(2*pi*I*Rational(7,48)) + Rational(-5,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -15
                                },
                                {'e': (Rational(-4,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -11},
                                {
                                    'e': (Rational(-56,1)*exp(2*pi*I*Rational(7,48)) + Rational(28,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -7
                                },
                                {'e': (Rational(-414,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -3},
                                {
                                    'e': (Rational(-308,1)*exp(2*pi*I*Rational(7,48)) + Rational(154,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 1
                                },
                                {'e': (Rational(140,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 5},
                                {
                                    'e': (Rational(-152,1)*exp(2*pi*I*Rational(7,48)) + Rational(76,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 9
                                },
                                {'e': (Rational(23,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 13},
                                {
                                    'e': (Rational(-6,1)*exp(2*pi*I*Rational(7,48)) + Rational(3,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 17
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(6,1)*exp(2*pi*I*Rational(7,48)) + Rational(-3,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -17
                                },
                                {'e': (Rational(-23,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -13},
                                {
                                    'e': (Rational(152,1)*exp(2*pi*I*Rational(7,48)) + Rational(-76,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -9
                                },
                                {'e': (Rational(-140,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -5},
                                {
                                    'e': (Rational(308,1)*exp(2*pi*I*Rational(7,48)) + Rational(-154,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -1
                                },
                                {'e': (Rational(414,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 3},
                                {
                                    'e': (Rational(56,1)*exp(2*pi*I*Rational(7,48)) + Rational(-28,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 7
                                },
                                {'e': (Rational(4,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 11},
                                {
                                    'e': (Rational(-10,1)*exp(2*pi*I*Rational(7,48)) + Rational(5,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 15
                                },
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 19}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-25,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -17},
                                {
                                    'e': (Rational(-204,1)*exp(2*pi*I*Rational(5,48)) + Rational(-204,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -13
                                },
                                {'e': (Rational(612,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -9},
                                {'e': (Rational(-4862,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -1},
                                {'e': (Rational(1428,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 7},
                                {
                                    'e': (Rational(-816,1)*exp(2*pi*I*Rational(5,48)) + Rational(-816,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 11
                                },
                                {'e': (Rational(-225,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 15},
                                {
                                    'e': (Rational(-4,1)*exp(2*pi*I*Rational(5,48)) + Rational(-4,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 19
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-4,1)*exp(2*pi*I*Rational(5,48)) + Rational(-4,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -19
                                },
                                {'e': (Rational(-225,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -15},
                                {
                                    'e': (Rational(-816,1)*exp(2*pi*I*Rational(5,48)) + Rational(-816,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(1428,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -7},
                                {'e': (Rational(-4862,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 1},
                                {'e': (Rational(612,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 9},
                                {
                                    'e': (Rational(-204,1)*exp(2*pi*I*Rational(5,48)) + Rational(-204,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 13
                                },
                                {'e': (Rational(-25,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 17}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-90,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -17},
                                {
                                    'e': (Rational(115,1)*exp(2*pi*I*Rational(5,48)) + Rational(115,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -13
                                },
                                {'e': (Rational(66,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -9},
                                {
                                    'e': (Rational(3562,1)*exp(2*pi*I*Rational(5,48)) + Rational(3562,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -5
                                },
                                {'e': (Rational(6006,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -1},
                                {'e': (Rational(3990,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 7},
                                {
                                    'e': (Rational(-362,1)*exp(2*pi*I*Rational(5,48)) + Rational(-362,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 11
                                },
                                {'e': (Rational(12,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 15},
                                {
                                    'e': (Rational(13,1)*exp(2*pi*I*Rational(5,48)) + Rational(13,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 19
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(13,1)*exp(2*pi*I*Rational(5,48)) + Rational(13,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -19
                                },
                                {'e': (Rational(12,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -15},
                                {
                                    'e': (Rational(-362,1)*exp(2*pi*I*Rational(5,48)) + Rational(-362,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(3990,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -7},
                                {'e': (Rational(6006,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 1},
                                {
                                    'e': (Rational(3562,1)*exp(2*pi*I*Rational(5,48)) + Rational(3562,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 5
                                },
                                {'e': (Rational(66,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 9},
                                {
                                    'e': (Rational(115,1)*exp(2*pi*I*Rational(5,48)) + Rational(115,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 13
                                },
                                {'e': (Rational(-90,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 17}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(6,1)*exp(2*pi*I*Rational(1,48)) + Rational(-3,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -17
                                },
                                {'e': (Rational(23,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -13},
                                {
                                    'e': (Rational(152,1)*exp(2*pi*I*Rational(1,48)) + Rational(-76,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -9
                                },
                                {'e': (Rational(140,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -5},
                                {
                                    'e': (Rational(308,1)*exp(2*pi*I*Rational(1,48)) + Rational(-154,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -1
                                },
                                {'e': (Rational(-414,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 3},
                                {
                                    'e': (Rational(56,1)*exp(2*pi*I*Rational(1,48)) + Rational(-28,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 7
                                },
                                {'e': (Rational(-4,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 11},
                                {
                                    'e': (Rational(-10,1)*exp(2*pi*I*Rational(1,48)) + Rational(5,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 15
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 19}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -19},
                                {
                                    'e': (Rational(-10,1)*exp(2*pi*I*Rational(1,48)) + Rational(5,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -15
                                },
                                {'e': (Rational(-4,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -11},
                                {
                                    'e': (Rational(56,1)*exp(2*pi*I*Rational(1,48)) + Rational(-28,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -7
                                },
                                {'e': (Rational(-414,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -3},
                                {
                                    'e': (Rational(308,1)*exp(2*pi*I*Rational(1,48)) + Rational(-154,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 1
                                },
                                {'e': (Rational(140,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 5},
                                {
                                    'e': (Rational(152,1)*exp(2*pi*I*Rational(1,48)) + Rational(-76,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 9
                                },
                                {'e': (Rational(23,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 13},
                                {
                                    'e': (Rational(6,1)*exp(2*pi*I*Rational(1,48)) + Rational(-3,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 17
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'q': [1, 1], 'twoM': -15},
                                {'q': [12, 1], 'twoM': -7},
                                {'q': [-26, 1], 'twoM': 1},
                                {'q': [12, 1], 'twoM': 9},
                                {'q': [1, 1], 'twoM': 17}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'q': [1, 1], 'twoM': -17},
                                {'q': [12, 1], 'twoM': -9},
                                {'q': [-26, 1], 'twoM': -1},
                                {'q': [12, 1], 'twoM': 7},
                                {'q': [1, 1], 'twoM': 15}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'q': [39, 1], 'twoM': -19},
                                {'q': [-8398, 1], 'twoM': -3},
                                {'q': [-11628, 1], 'twoM': 5},
                                {'q': [-513, 1], 'twoM': 13},
                                {'q': [20, 1], 'twoM': 21}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'q': [20, 1], 'twoM': -21},
                                {'q': [-513, 1], 'twoM': -13},
                                {'q': [-11628, 1], 'twoM': -5},
                                {'q': [-8398, 1], 'twoM': 3},
                                {'q': [39, 1], 'twoM': 19}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hg',
                    'dim': 2,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'q': [11, 1], 'twoM': -19},
                                {'q': [259, 1], 'twoM': -11},
                                {'q': [1430, 1], 'twoM': -3},
                                {'q': [-610, 1], 'twoM': 5},
                                {'q': [-65, 1], 'twoM': 13},
                                {'q': [-1, 1], 'twoM': 21}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'q': [1, 1], 'twoM': -21},
                                {'q': [65, 1], 'twoM': -13},
                                {'q': [610, 1], 'twoM': -5},
                                {'q': [-1430, 1], 'twoM': 3},
                                {'q': [-259, 1], 'twoM': 11},
                                {'q': [-11, 1], 'twoM': 19}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(560,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1120,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -19
                                },
                                {'e': (Rational(-4655,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -15},
                                {
                                    'e': (Rational(-27132,1)*exp(2*pi*I*Rational(3,48)) + Rational(54264,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(77520,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -7},
                                {'e': (Rational(58786,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 1},
                                {'e': (Rational(-54264,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 9},
                                {'e': (Rational(2485,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 17},
                                {
                                    'e': (Rational(-52,1)*exp(2*pi*I*Rational(3,48)) + Rational(104,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 21
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-52,1)*exp(2*pi*I*Rational(3,48)) + Rational(104,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -21
                                },
                                {'e': (Rational(2485,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -17},
                                {'e': (Rational(-54264,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -9},
                                {'e': (Rational(58786,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -1},
                                {'e': (Rational(77520,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 7},
                                {
                                    'e': (Rational(-27132,1)*exp(2*pi*I*Rational(3,48)) + Rational(54264,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 11
                                },
                                {'e': (Rational(-4655,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 15},
                                {
                                    'e': (Rational(560,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1120,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 19
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1900,1)*exp(2*pi*I*Rational(3,48)) + Rational(-3800,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -19
                                },
                                {'e': (Rational(-37235,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -15},
                                {
                                    'e': (Rational(28016,1)*exp(2*pi*I*Rational(3,48)) + Rational(-56032,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(410040,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -7},
                                {'e': (Rational(-803998,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 1},
                                {'e': (Rational(56032,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 9},
                                {
                                    'e': (Rational(100900,1)*exp(2*pi*I*Rational(3,48)) + Rational(-201800,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 13
                                },
                                {'e': (Rational(-18055,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 17},
                                {
                                    'e': (Rational(256,1)*exp(2*pi*I*Rational(3,48)) + Rational(-512,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 21
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(256,1)*exp(2*pi*I*Rational(3,48)) + Rational(-512,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -21
                                },
                                {'e': (Rational(-18055,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -17},
                                {
                                    'e': (Rational(100900,1)*exp(2*pi*I*Rational(3,48)) + Rational(-201800,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': -13
                                },
                                {'e': (Rational(56032,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -9},
                                {'e': (Rational(-803998,1)*exp(2*pi*I*Rational(1,16))), 'twoM': -1},
                                {'e': (Rational(410040,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 7},
                                {
                                    'e': (Rational(28016,1)*exp(2*pi*I*Rational(3,48)) + Rational(-56032,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 11
                                },
                                {'e': (Rational(-37235,1)*exp(2*pi*I*Rational(1,16))), 'twoM': 15},
                                {
                                    'e': (Rational(1900,1)*exp(2*pi*I*Rational(3,48)) + Rational(-3800,1)*exp(2*pi*I*Rational(11,48))),
                                    'twoM': 19
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-194,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -19},
                                {
                                    'e': (Rational(2146,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1073,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -15
                                },
                                {'e': (Rational(-1657,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -11},
                                {
                                    'e': (Rational(-4184,1)*exp(2*pi*I*Rational(7,48)) + Rational(2092,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -7
                                },
                                {
                                    'e': (Rational(-38948,1)*exp(2*pi*I*Rational(7,48)) + Rational(19474,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 1
                                },
                                {'e': (Rational(-29318,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 5},
                                {
                                    'e': (Rational(-17336,1)*exp(2*pi*I*Rational(7,48)) + Rational(8668,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 9
                                },
                                {'e': (Rational(2042,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 13},
                                {
                                    'e': (Rational(-46,1)*exp(2*pi*I*Rational(7,48)) + Rational(23,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 17
                                },
                                {'e': (Rational(-57,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 21}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-57,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -21},
                                {
                                    'e': (Rational(-46,1)*exp(2*pi*I*Rational(7,48)) + Rational(23,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -17
                                },
                                {'e': (Rational(2042,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -13},
                                {
                                    'e': (Rational(-17336,1)*exp(2*pi*I*Rational(7,48)) + Rational(8668,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -9
                                },
                                {'e': (Rational(-29318,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -5},
                                {
                                    'e': (Rational(-38948,1)*exp(2*pi*I*Rational(7,48)) + Rational(19474,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -1
                                },
                                {
                                    'e': (Rational(-4184,1)*exp(2*pi*I*Rational(7,48)) + Rational(2092,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 7
                                },
                                {'e': (Rational(-1657,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 11},
                                {
                                    'e': (Rational(2146,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1073,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 15
                                },
                                {'e': (Rational(-194,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 19}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-3,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -19},
                                {
                                    'e': (Rational(52,1)*exp(2*pi*I*Rational(7,48)) + Rational(-26,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -15
                                },
                                {'e': (Rational(-99,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -11},
                                {
                                    'e': (Rational(432,1)*exp(2*pi*I*Rational(7,48)) + Rational(-216,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -7
                                },
                                {'e': (Rational(730,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -3},
                                {
                                    'e': (Rational(504,1)*exp(2*pi*I*Rational(7,48)) + Rational(-252,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 1
                                },
                                {'e': (Rational(-126,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 5},
                                {
                                    'e': (Rational(48,1)*exp(2*pi*I*Rational(7,48)) + Rational(-24,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 9
                                },
                                {'e': (Rational(9,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 13},
                                {
                                    'e': (Rational(-12,1)*exp(2*pi*I*Rational(7,48)) + Rational(6,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 17
                                },
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 21}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -21},
                                {
                                    'e': (Rational(-12,1)*exp(2*pi*I*Rational(7,48)) + Rational(6,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -17
                                },
                                {'e': (Rational(9,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -13},
                                {
                                    'e': (Rational(48,1)*exp(2*pi*I*Rational(7,48)) + Rational(-24,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -9
                                },
                                {'e': (Rational(-126,1)*exp(2*pi*I*Rational(5,16))), 'twoM': -5},
                                {
                                    'e': (Rational(504,1)*exp(2*pi*I*Rational(7,48)) + Rational(-252,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': -1
                                },
                                {'e': (Rational(730,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 3},
                                {
                                    'e': (Rational(432,1)*exp(2*pi*I*Rational(7,48)) + Rational(-216,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 7
                                },
                                {'e': (Rational(-99,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 11},
                                {
                                    'e': (Rational(52,1)*exp(2*pi*I*Rational(7,48)) + Rational(-26,1)*exp(2*pi*I*Rational(15,48))),
                                    'twoM': 15
                                },
                                {'e': (Rational(-3,1)*exp(2*pi*I*Rational(5,16))), 'twoM': 19}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(52,1)*exp(2*pi*I*Rational(5,48)) + Rational(52,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -21
                                },
                                {'e': (Rational(2485,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -17},
                                {'e': (Rational(-54264,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -9},
                                {'e': (Rational(58786,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -1},
                                {'e': (Rational(77520,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 7},
                                {
                                    'e': (Rational(27132,1)*exp(2*pi*I*Rational(5,48)) + Rational(27132,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 11
                                },
                                {'e': (Rational(-4655,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 15},
                                {
                                    'e': (Rational(-560,1)*exp(2*pi*I*Rational(5,48)) + Rational(-560,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 19
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(560,1)*exp(2*pi*I*Rational(5,48)) + Rational(560,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -19
                                },
                                {'e': (Rational(4655,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -15},
                                {
                                    'e': (Rational(-27132,1)*exp(2*pi*I*Rational(5,48)) + Rational(-27132,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(-77520,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -7},
                                {'e': (Rational(-58786,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 1},
                                {'e': (Rational(54264,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 9},
                                {'e': (Rational(-2485,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 17},
                                {
                                    'e': (Rational(-52,1)*exp(2*pi*I*Rational(5,48)) + Rational(-52,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 21
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(256,1)*exp(2*pi*I*Rational(5,48)) + Rational(256,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -21
                                },
                                {'e': (Rational(18055,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -17},
                                {
                                    'e': (Rational(100900,1)*exp(2*pi*I*Rational(5,48)) + Rational(100900,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -13
                                },
                                {'e': (Rational(-56032,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -9},
                                {'e': (Rational(803998,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -1},
                                {'e': (Rational(-410040,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 7},
                                {
                                    'e': (Rational(28016,1)*exp(2*pi*I*Rational(5,48)) + Rational(28016,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 11
                                },
                                {'e': (Rational(37235,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 15},
                                {
                                    'e': (Rational(1900,1)*exp(2*pi*I*Rational(5,48)) + Rational(1900,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 19
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1900,1)*exp(2*pi*I*Rational(5,48)) + Rational(-1900,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -19
                                },
                                {'e': (Rational(-37235,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -15},
                                {
                                    'e': (Rational(-28016,1)*exp(2*pi*I*Rational(5,48)) + Rational(-28016,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': -11
                                },
                                {'e': (Rational(410040,1)*exp(2*pi*I*Rational(7,16))), 'twoM': -7},
                                {'e': (Rational(-803998,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 1},
                                {'e': (Rational(56032,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 9},
                                {
                                    'e': (Rational(-100900,1)*exp(2*pi*I*Rational(5,48)) + Rational(-100900,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 13
                                },
                                {'e': (Rational(-18055,1)*exp(2*pi*I*Rational(7,16))), 'twoM': 17},
                                {
                                    'e': (Rational(-256,1)*exp(2*pi*I*Rational(5,48)) + Rational(-256,1)*exp(2*pi*I*Rational(13,48))),
                                    'twoM': 21
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(57,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -21},
                                {
                                    'e': (Rational(-46,1)*exp(2*pi*I*Rational(1,48)) + Rational(23,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -17
                                },
                                {'e': (Rational(-2042,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -13},
                                {
                                    'e': (Rational(-17336,1)*exp(2*pi*I*Rational(1,48)) + Rational(8668,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -9
                                },
                                {'e': (Rational(29318,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -5},
                                {
                                    'e': (Rational(-38948,1)*exp(2*pi*I*Rational(1,48)) + Rational(19474,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -1
                                },
                                {
                                    'e': (Rational(-4184,1)*exp(2*pi*I*Rational(1,48)) + Rational(2092,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 7
                                },
                                {'e': (Rational(1657,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 11},
                                {
                                    'e': (Rational(2146,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1073,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 15
                                },
                                {'e': (Rational(194,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 19}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-194,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -19},
                                {
                                    'e': (Rational(-2146,1)*exp(2*pi*I*Rational(1,48)) + Rational(1073,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -15
                                },
                                {'e': (Rational(-1657,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -11},
                                {
                                    'e': (Rational(4184,1)*exp(2*pi*I*Rational(1,48)) + Rational(-2092,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -7
                                },
                                {
                                    'e': (Rational(38948,1)*exp(2*pi*I*Rational(1,48)) + Rational(-19474,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 1
                                },
                                {'e': (Rational(-29318,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 5},
                                {
                                    'e': (Rational(17336,1)*exp(2*pi*I*Rational(1,48)) + Rational(-8668,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 9
                                },
                                {'e': (Rational(2042,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 13},
                                {
                                    'e': (Rational(46,1)*exp(2*pi*I*Rational(1,48)) + Rational(-23,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 17
                                },
                                {'e': (Rational(-57,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 21}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '2G3hg',
                    'dim': 2,
                    'from': {'irrep': 'G3hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -21},
                                {
                                    'e': (Rational(12,1)*exp(2*pi*I*Rational(1,48)) + Rational(-6,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -17
                                },
                                {'e': (Rational(9,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -13},
                                {
                                    'e': (Rational(-48,1)*exp(2*pi*I*Rational(1,48)) + Rational(24,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -9
                                },
                                {'e': (Rational(-126,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -5},
                                {
                                    'e': (Rational(-504,1)*exp(2*pi*I*Rational(1,48)) + Rational(252,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -1
                                },
                                {'e': (Rational(730,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 3},
                                {
                                    'e': (Rational(-432,1)*exp(2*pi*I*Rational(1,48)) + Rational(216,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 7
                                },
                                {'e': (Rational(-99,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 11},
                                {
                                    'e': (Rational(-52,1)*exp(2*pi*I*Rational(1,48)) + Rational(26,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 15
                                },
                                {'e': (Rational(-3,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 19}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(3,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -19},
                                {
                                    'e': (Rational(52,1)*exp(2*pi*I*Rational(1,48)) + Rational(-26,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -15
                                },
                                {'e': (Rational(99,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -11},
                                {
                                    'e': (Rational(432,1)*exp(2*pi*I*Rational(1,48)) + Rational(-216,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': -7
                                },
                                {'e': (Rational(-730,1)*exp(2*pi*I*Rational(3,16))), 'twoM': -3},
                                {
                                    'e': (Rational(504,1)*exp(2*pi*I*Rational(1,48)) + Rational(-252,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 1
                                },
                                {'e': (Rational(126,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 5},
                                {
                                    'e': (Rational(48,1)*exp(2*pi*I*Rational(1,48)) + Rational(-24,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 9
                                },
                                {'e': (Rational(-9,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 13},
                                {
                                    'e': (Rational(-12,1)*exp(2*pi*I*Rational(1,48)) + Rational(6,1)*exp(2*pi*I*Rational(9,48))),
                                    'twoM': 17
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'twoM': 21}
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
        'from': 'double/2Oh#/subduction_basis',
        'full_set': 'double/2Oh#/subduction_basis/full_set',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            {'1G3hg': 0, '1G3hu': 0, '2G3hg': 0, '2G3hu': 0, 'E1hg': 1, 'E1hu': 0},
            {'1G3hg': 1, '1G3hu': 0, '2G3hg': 1, '2G3hu': 0, 'E1hg': 0, 'E1hu': 0},
            {'1G3hg': 1, '1G3hu': 0, '2G3hg': 1, '2G3hu': 0, 'E1hg': 1, 'E1hu': 0},
            {'1G3hg': 1, '1G3hu': 0, '2G3hg': 1, '2G3hu': 0, 'E1hg': 2, 'E1hu': 0},
            {'1G3hg': 2, '1G3hu': 0, '2G3hg': 2, '2G3hu': 0, 'E1hg': 1, 'E1hu': 0},
            {'1G3hg': 2, '1G3hu': 0, '2G3hg': 2, '2G3hu': 0, 'E1hg': 2, 'E1hu': 0},
            {'1G3hg': 2, '1G3hu': 0, '2G3hg': 2, '2G3hu': 0, 'E1hg': 3, 'E1hu': 0}
        ],
        'twoJ_max': 13,
        'u': [
            {'1G3hg': 0, '1G3hu': 0, '2G3hg': 0, '2G3hu': 0, 'E1hg': 0, 'E1hu': 1},
            {'1G3hg': 0, '1G3hu': 1, '2G3hg': 0, '2G3hu': 1, 'E1hg': 0, 'E1hu': 0},
            {'1G3hg': 0, '1G3hu': 1, '2G3hg': 0, '2G3hu': 1, 'E1hg': 0, 'E1hu': 1},
            {'1G3hg': 0, '1G3hu': 1, '2G3hg': 0, '2G3hu': 1, 'E1hg': 0, 'E1hu': 2},
            {'1G3hg': 0, '1G3hu': 2, '2G3hg': 0, '2G3hu': 2, 'E1hg': 0, 'E1hu': 1},
            {'1G3hg': 0, '1G3hu': 2, '2G3hg': 0, '2G3hu': 2, 'E1hg': 0, 'E1hu': 2},
            {'1G3hg': 0, '1G3hu': 2, '2G3hg': 0, '2G3hu': 2, 'E1hg': 0, 'E1hu': 3}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/Oh-Th#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n50',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n50',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n50',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n50',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n28',
                'class_size': 12,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n28',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n50',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n50',
                'order': 2,
                'record': 'double/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n50',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n50',
                'order': 2,
                'record': 'double/S2b#',
                'symbol': 'S_2b'
            },
            {
                'centralizer': 'n28',
                'class_size': 12,
                'covers': ['n00'],
                'id': 'n05',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n28',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n31',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n06',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n45',
                'order': 3,
                'record': 'double/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n38',
                'class_size': 3,
                'covers': ['n01'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n46',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n28',
                'class_size': 6,
                'covers': ['n01', 'n02'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n42',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n50',
                'class_size': 1,
                'covers': ['n01', 'n03', 'n04'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n50',
                'order': 4,
                'record': 'double/2S2#',
                'symbol': '2S_2'
            },
            {
                'centralizer': 'n38',
                'class_size': 3,
                'covers': ['n01'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n46',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n28',
                'class_size': 6,
                'covers': ['n01', 'n05'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n42',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n28',
                'class_size': 12,
                'covers': ['n02', 'n03', 'n05'],
                'id': 'n12',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n28',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n28',
                'class_size': 12,
                'covers': ['n02', 'n04', 'n05'],
                'id': 'n13',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n28',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n31',
                'class_size': 4,
                'covers': ['n01', 'n06'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n45',
                'order': 6,
                'record': 'double/2C3#',
                'symbol': '2C_3'
            },
            {
                'centralizer': 'n09',
                'class_size': 4,
                'covers': ['n02', 'n06'],
                'id': 'n15',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n45',
                'order': 6,
                'record': 'magnetic-double/D3-C3#',
                'symbol': 'D_3(C_3)'
            },
            {
                'centralizer': 'n09',
                'class_size': 4,
                'covers': ['n02', 'n06'],
                'id': 'n16',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n45',
                'order': 6,
                'record': 'magnetic-double/D3-C3#',
                'symbol': 'D_3(C_3)'
            },
            {
                'centralizer': 'n31',
                'class_size': 4,
                'covers': ['n03', 'n06'],
                'id': 'n17',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n45',
                'order': 6,
                'record': 'double/S6#',
                'symbol': 'S_6'
            },
            {
                'centralizer': 'n31',
                'class_size': 4,
                'covers': ['n04', 'n06'],
                'id': 'n18',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n45',
                'order': 6,
                'record': 'double/S6b#',
                'symbol': 'S_6b'
            },
            {
                'centralizer': 'n09',
                'class_size': 4,
                'covers': ['n05', 'n06'],
                'id': 'n19',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n45',
                'order': 6,
                'record': 'magnetic-double/C3v-C3#',
                'symbol': 'C_3v(C_3)'
            },
            {
                'centralizer': 'n09',
                'class_size': 4,
                'covers': ['n05', 'n06'],
                'id': 'n20',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n45',
                'order': 6,
                'record': 'magnetic-double/C3v-C3#',
                'symbol': 'C_3v(C_3)'
            },
            {
                'centralizer': 'n38',
                'class_size': 3,
                'covers': ['n07'],
                'id': 'n21',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n46',
                'order': 8,
                'record': 'magnetic-double/2C4-C2#',
                'symbol': '2C_4(C_2)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n07'],
                'id': 'n22',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n50',
                'order': 8,
                'record': 'double/2D2#',
                'symbol': '2D_2'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n07', 'n08'],
                'id': 'n23',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n46',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n38',
                'class_size': 3,
                'covers': ['n07', 'n09', 'n10'],
                'id': 'n24',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n46',
                'order': 8,
                'record': 'double/2C2h#',
                'symbol': '2C_2h'
            },
            {
                'centralizer': 'n38',
                'class_size': 3,
                'covers': ['n07'],
                'id': 'n25',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n46',
                'order': 8,
                'record': 'magnetic-double/2S4-C2#',
                'symbol': '2S_4(C_2)'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n07', 'n10'],
                'id': 'n26',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n12',
                'normal': False,
                'normalizer': 'n46',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n07', 'n11'],
                'id': 'n27',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n46',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n28',
                'class_size': 6,
                'covers': ['n08', 'n09', 'n11', 'n12', 'n13'],
                'id': 'n28',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n42',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n09',
                'class_size': 6,
                'covers': ['n08', 'n10', 'n11'],
                'id': 'n29',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n42',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n09',
                'class_size': 4,
                'covers': ['n08', 'n14', 'n15', 'n16'],
                'id': 'n30',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n45',
                'order': 12,
                'record': 'magnetic-double/2D3-C3#',
                'symbol': '2D_3(C_3)'
            },
            {
                'centralizer': 'n31',
                'class_size': 4,
                'covers': ['n09', 'n14', 'n17', 'n18'],
                'id': 'n31',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n45',
                'order': 12,
                'record': 'double/2S6#',
                'symbol': '2S_6'
            },
            {
                'centralizer': 'n09',
                'class_size': 4,
                'covers': ['n11', 'n14', 'n19', 'n20'],
                'id': 'n32',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n45',
                'order': 12,
                'record': 'magnetic-double/2C3v-C3#',
                'symbol': '2C_3v(C_3)'
            },
            {
                'centralizer': 'n09',
                'class_size': 4,
                'covers': ['n12', 'n15', 'n17', 'n19'],
                'id': 'n33',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n45',
                'order': 12,
                'record': 'magnetic-double/D3d-S6#',
                'symbol': 'D_3d(S_6)'
            },
            {
                'centralizer': 'n09',
                'class_size': 4,
                'covers': ['n13', 'n15', 'n18', 'n20'],
                'id': 'n34',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n45',
                'order': 12,
                'record': 'magnetic-double/D3d-S6b#',
                'symbol': 'D_3d(S_6)b'
            },
            {
                'centralizer': 'n09',
                'class_size': 4,
                'covers': ['n12', 'n16', 'n17', 'n20'],
                'id': 'n35',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n45',
                'order': 12,
                'record': 'magnetic-double/D3d-S6#',
                'symbol': 'D_3d(S_6)'
            },
            {
                'centralizer': 'n09',
                'class_size': 4,
                'covers': ['n13', 'n16', 'n18', 'n19'],
                'id': 'n36',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n45',
                'order': 12,
                'record': 'magnetic-double/D3d-S6b#',
                'symbol': 'D_3d(S_6)b'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n21', 'n22', 'n23'],
                'id': 'n37',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n19',
                'normal': False,
                'normalizer': 'n46',
                'order': 16,
                'record': 'magnetic-double/2D4-D2#',
                'symbol': '2D_4(D_2)'
            },
            {
                'centralizer': 'n38',
                'class_size': 3,
                'covers': ['n21', 'n24', 'n25'],
                'id': 'n38',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n20',
                'normal': False,
                'normalizer': 'n46',
                'order': 16,
                'record': 'magnetic-double/2C4h-C2h#',
                'symbol': '2C_4h(C_2h)'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n21', 'n26', 'n27'],
                'id': 'n39',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n21',
                'normal': False,
                'normalizer': 'n46',
                'order': 16,
                'record': 'magnetic-double/2C4v-C2v#',
                'symbol': '2C_4v(C_2v)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n22', 'n24', 'n26'],
                'id': 'n40',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n22',
                'normal': True,
                'normalizer': 'n50',
                'order': 16,
                'record': 'double/2D2h#',
                'symbol': '2D_2h'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n22', 'n25', 'n27'],
                'id': 'n41',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n23',
                'normal': False,
                'normalizer': 'n46',
                'order': 16,
                'record': 'magnetic-double/2D2d-D2#',
                'symbol': '2D_2d(D_2)'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n23', 'n24', 'n27', 'n28', 'n29'],
                'id': 'n42',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n24',
                'normal': False,
                'normalizer': 'n46',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n23', 'n25', 'n26'],
                'id': 'n43',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n25',
                'normal': False,
                'normalizer': 'n46',
                'order': 16,
                'record': 'magnetic-double/2D2d-C2v#',
                'symbol': '2D_2d(C_2v)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n14', 'n22'],
                'id': 'n44',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n26',
                'normal': True,
                'normalizer': 'n50',
                'order': 24,
                'record': 'double/2T#',
                'symbol': '2T'
            },
            {
                'centralizer': 'n09',
                'class_size': 4,
                'covers': ['n28', 'n30', 'n31', 'n32', 'n33', 'n34', 'n35', 'n36'],
                'id': 'n45',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n45',
                'order': 24,
                'record': 'magnetic-double/2D3d-S6#',
                'symbol': '2D_3d(S_6)'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n37', 'n38', 'n39', 'n40', 'n41', 'n42', 'n43'],
                'id': 'n46',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n46',
                'order': 32,
                'record': 'magnetic-double/2D4h-D2h#',
                'symbol': '2D_4h(D_2h)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n30', 'n37', 'n44'],
                'id': 'n47',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n29',
                'normal': True,
                'normalizer': 'n50',
                'order': 48,
                'record': 'magnetic-double/2O-T#',
                'symbol': '2O(T)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n31', 'n40', 'n44'],
                'id': 'n48',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n50',
                'order': 48,
                'record': 'double/2Th#',
                'symbol': '2T_h'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n32', 'n41', 'n44'],
                'id': 'n49',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n50',
                'order': 48,
                'record': 'magnetic-double/2Td-T#',
                'symbol': '2T_d(T)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n45', 'n46', 'n47', 'n48', 'n49'],
                'id': 'n50',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n32',
                'normal': True,
                'normalizer': 'n50',
                'order': 96,
                'record': 'magnetic-double/2Oh-Th#',
                'symbol': '2O_h(T_h)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': 'E1hg',
            'symmetrized_cube': [
                {'corepresentation': '1G3hg', 'multiplicity': 1},
                {'corepresentation': '2G3hg', 'multiplicity': 1}
            ],
            'symmetrized_square': [{'corepresentation': 'Tg', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': '2Eg', 'multiplicity': 1}],
            'corepresentation': '1G3hg',
            'symmetrized_cube': [
                {'corepresentation': '1G3hg', 'multiplicity': 1},
                {'corepresentation': '2G3hg', 'multiplicity': 1}
            ],
            'symmetrized_square': [{'corepresentation': 'Tg', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': '1Eg', 'multiplicity': 1}],
            'corepresentation': '2G3hg',
            'symmetrized_cube': [
                {'corepresentation': '1G3hg', 'multiplicity': 1},
                {'corepresentation': '2G3hg', 'multiplicity': 1}
            ],
            'symmetrized_square': [{'corepresentation': 'Tg', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': 'E1hu',
            'symmetrized_cube': [
                {'corepresentation': '1G3hu', 'multiplicity': 1},
                {'corepresentation': '2G3hu', 'multiplicity': 1}
            ],
            'symmetrized_square': [{'corepresentation': 'Tg', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': '2Eg', 'multiplicity': 1}],
            'corepresentation': '1G3hu',
            'symmetrized_cube': [
                {'corepresentation': '1G3hu', 'multiplicity': 1},
                {'corepresentation': '2G3hu', 'multiplicity': 1}
            ],
            'symmetrized_square': [{'corepresentation': 'Tg', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': '1Eg', 'multiplicity': 1}],
            'corepresentation': '2G3hu',
            'symmetrized_cube': [
                {'corepresentation': '1G3hu', 'multiplicity': 1},
                {'corepresentation': '2G3hu', 'multiplicity': 1}
            ],
            'symmetrized_square': [{'corepresentation': 'Tg', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2Th#/character_table/irreps',
    'vector_corepresentations': 'magnetic/Oh-Th#/corepresentations',
    'vector_products': 'magnetic/Oh-Th#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 8, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 3], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 8, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1G3hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 3], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 8, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2G3hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 3], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 8, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 3], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 8, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1G3hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 3], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 8, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2G3hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 3], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 8, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 3], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 14, '1,3': 0, '2,1': 0, '2,2': 28, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 14, '1,3': 22, '2,1': 14, '2,2': 28, '3,1': 22},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 14, '2,2': 28, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 0, '1,3': 18, '2,1': 0, '2,2': 28, '3,1': 18},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 3], 'numerator': [2, 1, 2, 1, 2]},
                'axial_odd': {'denominator': [1, 2, 3], 'numerator': [2, 1, 1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [2, 0, 2, 0, 3, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [2, 0, 2, 0, 3, 0, 1]}
            }
        }
    ]
}
