# Th-1p (T_h1'): data/json/Th-1p.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['Ag', '1Eg', 'Tg', 'Au', '1Eu', 'Tu'],
        'kind': 'table',
        'products': [
            {
                'a': 'Ag',
                'b': 'Ag',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1Eg',
                'couplings': [
                    {
                        'c': '1Eg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': 'Tg',
                'couplings': [
                    {
                        'c': 'Tg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': 'Au',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1Eu',
                'couplings': [
                    {
                        'c': '1Eu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': 'Tu',
                'couplings': [
                    {
                        'c': 'Tu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1Eg',
                'b': '1Eg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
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
                        'c': 'Ag',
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
                        'N': Rational(1,1),
                        'c': '1Eg',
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
                'a': '1Eg',
                'b': 'Tg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Tg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 3},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Tg',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1, 'k': 3},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 3
                                    }
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1Eg',
                'b': 'Au',
                'couplings': [
                    {
                        'c': '1Eu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1Eg',
                'b': '1Eu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Au',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Au',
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
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1Eu',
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
                'a': '1Eg',
                'b': 'Tu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Tu',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 3},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Tu',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1, 'k': 3},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 3
                                    }
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'Tg',
                'b': 'Tg',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': '1Eg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/21/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'Tg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/21/couplings/3',
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'c': 'Tg',
                        'kappa': 2,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/21/couplings/4',
                        'separation': 'exchange-antisymmetric'
                    }
                ]
            },
            {
                'a': 'Tg',
                'b': 'Au',
                'couplings': [
                    {
                        'c': 'Tu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Tg',
                'b': '1Eu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Tu',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 1, 'k': 2}]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 1},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Tu',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    },
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 3, 'k': 1},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 3,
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
                'a': 'Tg',
                'b': 'Tu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': '1Eu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/25/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'Tu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/25/couplings/3',
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'c': 'Tu',
                        'kappa': 2,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/25/couplings/4',
                        'separation': 'exchange-antisymmetric'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': 'Au',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1Eu',
                'couplings': [
                    {
                        'c': '1Eg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': 'Tu',
                'couplings': [
                    {
                        'c': 'Tg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1Eu',
                'b': '1Eu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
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
                        'c': 'Ag',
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
                        'N': Rational(1,1),
                        'c': '1Eg',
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
                'a': '1Eu',
                'b': 'Tu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Tg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 3},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Tg',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1, 'k': 3},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 3
                                    }
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'Tu',
                'b': 'Tu',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': '1Eg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/35/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'Tg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/35/couplings/3',
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'c': 'Tg',
                        'kappa': 2,
                        'phase': '1',
                        'pointer': 'rotation/Th#/clebsch_gordan/products/35/couplings/4',
                        'separation': 'exchange-antisymmetric'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [
            [
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1)
            ],
            [
                Rational(2,1),
                Rational(-1,1),
                Rational(2,1),
                Rational(2,1),
                Rational(-1,1),
                Rational(2,1)
            ],
            [
                Rational(3,1),
                Rational(0,1),
                Rational(-1,1),
                Rational(3,1),
                Rational(0,1),
                Rational(-1,1)
            ],
            [
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1)
            ],
            [
                Rational(2,1),
                Rational(-1,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(1,1),
                Rational(-2,1)
            ],
            [
                Rational(3,1),
                Rational(0,1),
                Rational(-1,1),
                Rational(-3,1),
                Rational(0,1),
                Rational(1,1)
            ]
        ],
        'classes': [['E'], ['C3', 'C32'], ['C2'], ['i'], ['S6', 'S65'], ['sh']],
        'rows': [['Ag'], ['1Eg', '2Eg'], ['Tg'], ['Au'], ['1Eu', '2Eu'], ['Tu']]
    },
    'corepresentations': [
        {
            'N': 'rotation/Th#/clebsch_gordan/products/0/couplings/0',
            'case': 'a',
            'irrep': 'Ag'
        },
        {'case': 'c', 'irrep': '1Eg', 'partner': '2Eg'},
        {
            'N': 'rotation/Th#/clebsch_gordan/products/21/couplings/0',
            'case': 'a',
            'irrep': 'Tg'
        },
        {
            'N': 'rotation/Th#/clebsch_gordan/products/26/couplings/0',
            'case': 'a',
            'irrep': 'Au'
        },
        {'case': 'c', 'irrep': '1Eu', 'partner': '2Eu'},
        {
            'N': 'rotation/Th#/clebsch_gordan/products/35/couplings/0',
            'case': 'a',
            'irrep': 'Tu'
        }
    ],
    'fusion': {
        'corepresentations': ['Ag', '1Eg', 'Tg', 'Au', '1Eu', 'Tu'],
        'products': [
            {'a': 'Ag', 'b': 'Ag', 'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]},
            {'a': 'Ag', 'b': '1Eg', 'terms': [{'corepresentation': '1Eg', 'multiplicity': 1}]},
            {'a': 'Ag', 'b': 'Tg', 'terms': [{'corepresentation': 'Tg', 'multiplicity': 1}]},
            {'a': 'Ag', 'b': 'Au', 'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]},
            {'a': 'Ag', 'b': '1Eu', 'terms': [{'corepresentation': '1Eu', 'multiplicity': 1}]},
            {'a': 'Ag', 'b': 'Tu', 'terms': [{'corepresentation': 'Tu', 'multiplicity': 1}]},
            {
                'a': '1Eg',
                'b': '1Eg',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 2},
                    {'corepresentation': '1Eg', 'multiplicity': 1}
                ]
            },
            {'a': '1Eg', 'b': 'Tg', 'terms': [{'corepresentation': 'Tg', 'multiplicity': 2}]},
            {'a': '1Eg', 'b': 'Au', 'terms': [{'corepresentation': '1Eu', 'multiplicity': 1}]},
            {
                'a': '1Eg',
                'b': '1Eu',
                'terms': [
                    {'corepresentation': 'Au', 'multiplicity': 2},
                    {'corepresentation': '1Eu', 'multiplicity': 1}
                ]
            },
            {'a': '1Eg', 'b': 'Tu', 'terms': [{'corepresentation': 'Tu', 'multiplicity': 2}]},
            {
                'a': 'Tg',
                'b': 'Tg',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 1},
                    {'corepresentation': '1Eg', 'multiplicity': 1},
                    {'corepresentation': 'Tg', 'multiplicity': 2}
                ]
            },
            {'a': 'Tg', 'b': 'Au', 'terms': [{'corepresentation': 'Tu', 'multiplicity': 1}]},
            {'a': 'Tg', 'b': '1Eu', 'terms': [{'corepresentation': 'Tu', 'multiplicity': 2}]},
            {
                'a': 'Tg',
                'b': 'Tu',
                'terms': [
                    {'corepresentation': 'Au', 'multiplicity': 1},
                    {'corepresentation': '1Eu', 'multiplicity': 1},
                    {'corepresentation': 'Tu', 'multiplicity': 2}
                ]
            },
            {'a': 'Au', 'b': 'Au', 'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]},
            {'a': 'Au', 'b': '1Eu', 'terms': [{'corepresentation': '1Eg', 'multiplicity': 1}]},
            {'a': 'Au', 'b': 'Tu', 'terms': [{'corepresentation': 'Tg', 'multiplicity': 1}]},
            {
                'a': '1Eu',
                'b': '1Eu',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 2},
                    {'corepresentation': '1Eg', 'multiplicity': 1}
                ]
            },
            {'a': '1Eu', 'b': 'Tu', 'terms': [{'corepresentation': 'Tg', 'multiplicity': 2}]},
            {
                'a': 'Tu',
                'b': 'Tu',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 1},
                    {'corepresentation': '1Eg', 'multiplicity': 1},
                    {'corepresentation': 'Tg', 'multiplicity': 2}
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/Th#',
        'abstract_type': 'Z_2 x Z_2 x A_4',
        'alternative_names': [{'source': 'ChenGuLiuWen2013', 'symbol': 'T_h x Z_2^T'}],
        'centralizer': {'normalizer_index': 24, 'symbol': "C_i1'"},
        'gap_smallgroup_id': [48, 49],
        'hermann_mauguin': "m-31'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/T#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/Th#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/Th#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/Th#'
            }
        },
        'magnetic_type': 'II',
        'normalizer': {'index': 2, 'symbol': "O_h1'"},
        'preimage': 'magnetic-double/2Th-1p#',
        'symbol': "T_h1'",
        'symmetry_number': 'rotation/Th#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/Th#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'Ag',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '1'}], 'degree': 1}],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            },
            {
                'case': 'c',
                'complete': True,
                'corepresentation': '1Eg',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '3,0'},
                            {'e': Rational(1,1), 'exponents': '0,3'}
                        ],
                        'degree': 3
                    },
                    {
                        'components': [{'exponents': '3,0', 'q': [1, 1]}, {'exponents': '0,3', 'q': [-1, 1]}],
                        'degree': 3,
                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                    }
                ],
                'hilbert_series': {'denominator': [2, 3], 'numerator': [1, 0, 0, 1]}
            },
            {
                'case': 'a',
                'complete': True,
                'conjugator': 'rotation/Th#/subduction_unitary/levels/0/chain/image/conjugator',
                'corepresentation': 'Tg',
                'dim': 3,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                    {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 3},
                    {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 4},
                    {'components': [{'e': Rational(1,1), 'generator': 4}], 'degree': 6}
                ],
                'hilbert_series': {
                    'denominator': 'rotation/Th#/subduction_unitary/levels/0/symmetric/generating_function/denominator',
                    'numerator': 'rotation/Th#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients'
                },
                'ring': 'rotation/T#/invariants'
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'Au',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'c',
                'complete': True,
                'corepresentation': '1Eu',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '6,0'},
                            {'e': Rational(1,1), 'exponents': '0,6'}
                        ],
                        'degree': 6
                    },
                    {
                        'components': [{'exponents': '6,0', 'q': [1, 1]}, {'exponents': '0,6', 'q': [-1, 1]}],
                        'degree': 6,
                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                    }
                ],
                'hilbert_series': {'denominator': [2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
            },
            {
                'case': 'a',
                'complete': True,
                'conjugator': 'rotation/Th#/subduction_unitary/levels/1/chain/image/conjugator',
                'corepresentation': 'Tu',
                'dim': 3,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                    {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 4},
                    {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 6},
                    {'components': [{'e': Rational(1,1), 'generator': 4}], 'degree': 6}
                ],
                'hilbert_series': {
                    'denominator': 'rotation/Th#/subduction_unitary/levels/1/symmetric/generating_function/denominator',
                    'numerator': 'rotation/Th#/subduction_unitary/levels/1/symmetric/generating_function/numerators/0/coefficients'
                },
                'ring': 'rotation/Th#/invariants'
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/g/table/0/Ag'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/u/table/1/Ag'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/g/table/2/Ag'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/u/table/3/Ag'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/g/table/4/Ag'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/u/table/0/Ag'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/g/table/1/Ag'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/u/table/2/Ag'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/g/table/3/Ag'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/u/table/4/Ag'
            }
        ],
        'rings': {
            'axial_even': 'rotation/T#/invariants',
            'axial_odd': 'rotation/Th#/invariants',
            'polar_even': 'rotation/Th#/invariants',
            'polar_odd': 'rotation/Th#/invariants'
        },
        'two_vectors': {
            'counts': [
                {'a': 1, 'b': 1, 'count': 0},
                {'a': 1, 'b': 2, 'count': 0},
                {'a': 1, 'b': 3, 'count': 0},
                {'a': 1, 'b': 4, 'count': 0},
                {'a': 1, 'b': 5, 'count': 0},
                {'a': 2, 'b': 1, 'count': 0},
                {'a': 2, 'b': 2, 'count': 4},
                {'a': 2, 'b': 3, 'count': 0},
                {'a': 2, 'b': 4, 'count': 9},
                {'a': 3, 'b': 1, 'count': 0},
                {'a': 3, 'b': 2, 'count': 0},
                {'a': 3, 'b': 3, 'count': 0},
                {'a': 4, 'b': 1, 'count': 0},
                {'a': 4, 'b': 2, 'count': 9},
                {'a': 5, 'b': 1, 'count': 0}
            ],
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': [
                {'a': 1, 'b': 1, 'basis': []},
                {'a': 1, 'b': 2, 'basis': []},
                {'a': 1, 'b': 3, 'basis': []},
                {'a': 2, 'b': 1, 'basis': []},
                'rotation/Th#/invariants/vector_pairs/1/polynomials/4',
                {'a': 3, 'b': 1, 'basis': []}
            ]
        },
        'vector_pairs': [
            {
                'counts': 'rotation/Th#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/Th#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 4},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 9},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 9},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {'a': 1, 'b': 2, 'basis': []},
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/Th#/invariants/vector_pairs/0/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/Th#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/Th#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/Th#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/Th#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/Th#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/Th#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 4},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 9},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 9},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {'a': 1, 'b': 2, 'basis': []},
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/Th#/invariants/vector_pairs/1/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/Th#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/Th#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 1},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 3},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 4},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 9},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 4},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 9},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['axial_even', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {
                                '0,0,1;1,1,0': Rational(1,1),
                                '0,1,0;1,0,1': Rational(1,1),
                                '1,0,0;0,1,1': Rational(1,1)
                            }
                        ]
                    },
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/Th#/invariants/vector_pairs/2/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/Th#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/Th#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/Th-1p.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'Ag',
                'operators': {'even': [{'corepresentation': 'Ag', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [4, 6], 'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'blocks': ['1Eg', '2Eg'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1Eg',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'Ag', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 0,
                    'first_rank_splitting': {'even': 2, 'odd': 0},
                    'g_matrix_rank': 0,
                    'octupolar': 1,
                    'operator_span': 0,
                    'splits_first_order': {'electric': [2], 'magnetic-toroidal': [0]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 0, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [4, 6], 'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 3,
                'kramers': False,
                'level': 'Tg',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'multiplicity': 1},
                        {'corepresentation': 'Tg', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'Tg', 'multiplicity': 1}]
                },
                'properties': {
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 0, 3, 0, 5]},
                    'electric-toroidal': {'count': [0, 1, 0, 3, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'Au',
                'operators': {'even': [{'corepresentation': 'Ag', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [4, 6], 'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'blocks': ['1Eu', '2Eu'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1Eu',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'Ag', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 0,
                    'first_rank_splitting': {'even': 2, 'odd': 0},
                    'g_matrix_rank': 0,
                    'octupolar': 1,
                    'operator_span': 0,
                    'splits_first_order': {'electric': [2], 'magnetic-toroidal': [0]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 0, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [4, 6], 'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 3,
                'kramers': False,
                'level': 'Tu',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'multiplicity': 1},
                        {'corepresentation': 'Tg', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'Tg', 'multiplicity': 1}]
                },
                'properties': {
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 0, 3, 0, 5]},
                    'electric-toroidal': {'count': [0, 1, 0, 3, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 1]}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'multiplicity': 1},
                        {'corepresentation': 'Tg', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'Tg', 'multiplicity': 1}]
                },
                'properties': {
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 0, 3, 0, 5]},
                    'electric-toroidal': {'count': [0, 1, 0, 3, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 1]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ag', 'multiplicity': 2},
                        {'corepresentation': '1Eg', 'multiplicity': 2},
                        {'corepresentation': 'Tg', 'multiplicity': 3}
                    ],
                    'odd': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': 'Tg', 'multiplicity': 3}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 9,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 0, 7, 0, 12]},
                    'electric-toroidal': {'count': [0, 3, 0, 8, 0]},
                    'magnetic': {'count': [0, 3, 0, 7, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 0, 7]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [2, 0, 3]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 3, 0, 2]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 3, 0, 4, 0, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [1, 0, 2, 0, 4, 0, 3]}
                }
            }
        ]
    },
    'permutation_representations': 'rotation/Th#/permutation_representations',
    'schema': 'point-group-atlas/magnetic/group/1',
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {'1Eg': 0, '1Eu': 0, 'Ag': 1, 'Au': 0, 'Tg': 0, 'Tu': 0},
            {'1Eg': 0, '1Eu': 0, 'Ag': 0, 'Au': 0, 'Tg': 1, 'Tu': 0},
            {'1Eg': 1, '1Eu': 0, 'Ag': 0, 'Au': 0, 'Tg': 1, 'Tu': 0},
            {'1Eg': 0, '1Eu': 0, 'Ag': 1, 'Au': 0, 'Tg': 2, 'Tu': 0},
            {'1Eg': 1, '1Eu': 0, 'Ag': 1, 'Au': 0, 'Tg': 2, 'Tu': 0},
            {'1Eg': 1, '1Eu': 0, 'Ag': 0, 'Au': 0, 'Tg': 3, 'Tu': 0},
            {'1Eg': 1, '1Eu': 0, 'Ag': 2, 'Au': 0, 'Tg': 3, 'Tu': 0}
        ],
        'u': [
            {'1Eg': 0, '1Eu': 0, 'Ag': 0, 'Au': 1, 'Tg': 0, 'Tu': 0},
            {'1Eg': 0, '1Eu': 0, 'Ag': 0, 'Au': 0, 'Tg': 0, 'Tu': 1},
            {'1Eg': 0, '1Eu': 1, 'Ag': 0, 'Au': 0, 'Tg': 0, 'Tu': 1},
            {'1Eg': 0, '1Eu': 0, 'Ag': 0, 'Au': 1, 'Tg': 0, 'Tu': 2},
            {'1Eg': 0, '1Eu': 1, 'Ag': 0, 'Au': 1, 'Tg': 0, 'Tu': 2},
            {'1Eg': 0, '1Eu': 1, 'Ag': 0, 'Au': 0, 'Tg': 0, 'Tu': 3},
            {'1Eg': 0, '1Eu': 1, 'Ag': 0, 'Au': 2, 'Tg': 0, 'Tu': 3}
        ]
    },
    'subduction_o3': 'rotation/Th#/subduction_o3',
    'subgroup_lattice': {
        'nodes': [
            {
                'centralizer': 'n38',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n38',
                'order': 1,
                'record': 'rotation/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n34',
                'class_size': 3,
                'covers': ['n00'],
                'id': 'n01',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n34',
                'order': 2,
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': 'n38',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n02',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n38',
                'order': 2,
                'record': 'rotation/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n34',
                'class_size': 3,
                'covers': ['n00'],
                'id': 'n03',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n34',
                'order': 2,
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': 'n38',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n04',
                'magnetic_type': 'II',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n38',
                'order': 2,
                'record': 'magnetic/C1-1p#',
                'symbol': "C_11'"
            },
            {
                'centralizer': 'n34',
                'class_size': 3,
                'covers': ['n00'],
                'id': 'n05',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n34',
                'order': 2,
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n38',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n06',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n38',
                'order': 2,
                'record': 'magnetic/S2-C1#',
                'symbol': 'S_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n34',
                'class_size': 3,
                'covers': ['n00'],
                'id': 'n07',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n34',
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n33',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n08',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n33',
                'order': 3,
                'record': 'rotation/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n09',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n38',
                'order': 4,
                'record': 'rotation/D2#',
                'symbol': 'D_2'
            },
            {
                'centralizer': 'n34',
                'class_size': 3,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n10',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n34',
                'order': 4,
                'record': 'rotation/C2h#',
                'symbol': 'C_2h'
            },
            {
                'centralizer': 'n34',
                'class_size': 3,
                'covers': ['n01', 'n03'],
                'id': 'n11',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n34',
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': 'n34',
                'class_size': 3,
                'covers': ['n01', 'n04', 'n05'],
                'id': 'n12',
                'magnetic_type': 'II',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n34',
                'order': 4,
                'record': 'magnetic/C2-1p#',
                'symbol': "C_21'"
            },
            {
                'centralizer': 'n38',
                'class_size': 1,
                'covers': ['n02', 'n04', 'n06'],
                'id': 'n13',
                'magnetic_type': 'II',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n38',
                'order': 4,
                'record': 'magnetic/S2-1p#',
                'symbol': "S_21'"
            },
            {
                'centralizer': 'n34',
                'class_size': 3,
                'covers': ['n03', 'n04', 'n07'],
                'id': 'n14',
                'magnetic_type': 'II',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n34',
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': 'n34',
                'class_size': 3,
                'covers': ['n01', 'n05'],
                'id': 'n15',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n34',
                'order': 4,
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n34',
                'class_size': 3,
                'covers': ['n01', 'n06', 'n07'],
                'id': 'n16',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n34',
                'order': 4,
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n34',
                'class_size': 3,
                'covers': ['n02', 'n05', 'n07'],
                'id': 'n17',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n34',
                'order': 4,
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'member': 0, 'node': 'n02'}
            },
            {
                'centralizer': 'n34',
                'class_size': 3,
                'covers': ['n03', 'n05', 'n06'],
                'id': 'n18',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n34',
                'order': 4,
                'record': 'magnetic/C2h-C1v#',
                'symbol': 'C_2h(C_1v)',
                'unitary': {'member': 0, 'node': 'n03'}
            },
            {
                'centralizer': 'n34',
                'class_size': 3,
                'covers': ['n01', 'n07'],
                'id': 'n19',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n34',
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n34',
                'class_size': 3,
                'covers': ['n03', 'n05', 'n07'],
                'id': 'n20',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n34',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 1, 'node': 'n03'}
            },
            {
                'centralizer': 'n34',
                'class_size': 3,
                'covers': ['n03', 'n05', 'n07'],
                'id': 'n21',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n34',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 2, 'node': 'n03'}
            },
            {
                'centralizer': 'n33',
                'class_size': 4,
                'covers': ['n02', 'n08'],
                'id': 'n22',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n33',
                'order': 6,
                'record': 'rotation/S6#',
                'symbol': 'S_6'
            },
            {
                'centralizer': 'n33',
                'class_size': 4,
                'covers': ['n04', 'n08'],
                'id': 'n23',
                'magnetic_type': 'II',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n33',
                'order': 6,
                'record': 'magnetic/C3-1p#',
                'symbol': "C_31'"
            },
            {
                'centralizer': 'n33',
                'class_size': 4,
                'covers': ['n06', 'n08'],
                'id': 'n24',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n33',
                'order': 6,
                'record': 'magnetic/S6-C3#',
                'symbol': 'S_6(C_3)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n09', 'n10', 'n11'],
                'id': 'n25',
                'magnetic_type': 'I',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n38',
                'order': 8,
                'record': 'rotation/D2h#',
                'symbol': 'D_2h'
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n09', 'n12', 'n15'],
                'id': 'n26',
                'magnetic_type': 'II',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n38',
                'order': 8,
                'record': 'magnetic/D2-1p#',
                'symbol': "D_21'"
            },
            {
                'centralizer': 'n34',
                'class_size': 3,
                'covers': ['n10', 'n12', 'n13', 'n14', 'n16', 'n17', 'n18'],
                'id': 'n27',
                'magnetic_type': 'II',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n34',
                'order': 8,
                'record': 'magnetic/C2h-1p#',
                'symbol': "C_2h1'"
            },
            {
                'centralizer': 'n34',
                'class_size': 3,
                'covers': ['n11', 'n12', 'n14', 'n19', 'n20', 'n21'],
                'id': 'n28',
                'magnetic_type': 'II',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n34',
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n09', 'n16', 'n19'],
                'id': 'n29',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n38',
                'order': 8,
                'record': 'magnetic/D2h-D2#',
                'symbol': 'D_2h(D_2)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {
                'centralizer': 'n34',
                'class_size': 3,
                'covers': ['n10', 'n15', 'n17', 'n19', 'n20', 'n21'],
                'id': 'n30',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n34',
                'order': 8,
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'member': 0, 'node': 'n06'}
            },
            {
                'centralizer': 'n34',
                'class_size': 3,
                'covers': ['n11', 'n15', 'n16', 'n18', 'n20', 'n21'],
                'id': 'n31',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n34',
                'order': 8,
                'record': 'magnetic/D2h-C2v#',
                'symbol': 'D_2h(C_2v)',
                'unitary': {'member': 0, 'node': 'n07'}
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n08', 'n09'],
                'id': 'n32',
                'magnetic_type': 'I',
                'node': 'n10',
                'normal': True,
                'normalizer': 'n38',
                'order': 12,
                'record': 'rotation/T#',
                'symbol': 'T'
            },
            {
                'centralizer': 'n33',
                'class_size': 4,
                'covers': ['n13', 'n22', 'n23', 'n24'],
                'id': 'n33',
                'magnetic_type': 'II',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n33',
                'order': 12,
                'record': 'magnetic/S6-1p#',
                'symbol': "S_61'"
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n25', 'n26', 'n27', 'n28', 'n29', 'n30', 'n31'],
                'id': 'n34',
                'magnetic_type': 'II',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n38',
                'order': 16,
                'record': 'magnetic/D2h-1p#',
                'symbol': "D_2h1'"
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n22', 'n25', 'n32'],
                'id': 'n35',
                'magnetic_type': 'I',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n38',
                'order': 24,
                'record': 'rotation/Th#',
                'symbol': 'T_h'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n23', 'n26', 'n32'],
                'id': 'n36',
                'magnetic_type': 'II',
                'node': 'n10',
                'normal': True,
                'normalizer': 'n38',
                'order': 24,
                'record': 'magnetic/T-1p#',
                'symbol': "T1'"
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n24', 'n29', 'n32'],
                'id': 'n37',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n38',
                'order': 24,
                'record': 'magnetic/Th-T#',
                'symbol': 'T_h(T)',
                'unitary': {'member': 0, 'node': 'n10'}
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n33', 'n34', 'n35', 'n36', 'n37'],
                'id': 'n38',
                'magnetic_type': 'II',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n38',
                'order': 48,
                'record': 'magnetic/Th-1p#',
                'symbol': "T_h1'"
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'Ag',
            'symmetrized_cube': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': '1Eg',
            'symmetrized_cube': [
                {'corepresentation': 'Ag', 'multiplicity': 2},
                {'corepresentation': '1Eg', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Tg', 'multiplicity': 1}],
            'corepresentation': 'Tg',
            'symmetrized_cube': [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': 'Tg', 'multiplicity': 3}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'multiplicity': 1},
                {'corepresentation': 'Tg', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'Au',
            'symmetrized_cube': [{'corepresentation': 'Au', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': '1Eu',
            'symmetrized_cube': [
                {'corepresentation': 'Au', 'multiplicity': 2},
                {'corepresentation': '1Eu', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Tg', 'multiplicity': 1}],
            'corepresentation': 'Tu',
            'symmetrized_cube': [
                {'corepresentation': 'Au', 'multiplicity': 1},
                {'corepresentation': 'Tu', 'multiplicity': 3}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'multiplicity': 1},
                {'corepresentation': 'Tg', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/Th#/character_table/irreps',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 4, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 4, '3,1': 3},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 4, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 4, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'Ag',
            'series': {
                'axial_even': {'denominator': [2, 3, 4], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 1, '1,3': 9, '2,1': 1, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 1, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 12, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1Eg',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1, 0, 2, 1, 2, 0, 1, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 5, '1,3': 0, '2,1': 0, '2,2': 20, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 5, '1,3': 16, '2,1': 5, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 5, '2,2': 20, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 20, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'Tg',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 1, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 4, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 4, '3,1': 3},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 4, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 4, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'Au',
            'series': {
                'axial_even': {'denominator': [2, 3, 4], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 1, '1,3': 9, '2,1': 1, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 1, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 12, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1Eu',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1, 0, 2, 1, 2, 0, 1, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 5, '1,3': 0, '2,1': 0, '2,2': 20, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 5, '1,3': 16, '2,1': 5, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 5, '2,2': 20, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 20, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'Tu',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 1, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 5, '1,3': 0, '2,1': 0, '2,2': 20, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 5, '1,3': 16, '2,1': 5, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 5, '2,2': 20, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 20, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 1, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 16, '1,3': 0, '2,1': 0, '2,2': 48, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 16, '1,3': 39, '2,1': 16, '2,2': 48, '3,1': 39},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 16, '2,2': 48, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 0, '1,3': 24, '2,1': 0, '2,2': 48, '3,1': 24},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [2, 1, 2]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [2, 3, 5, 4, 5, 2, 3, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [2, 0, 3]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [2, 0, 3]}
            }
        }
    ]
}
