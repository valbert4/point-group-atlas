# C11-1p (C_111'): data/json/C11-1p.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['A', '1E1', '1E2', '1E3', '1E4', '1E5'],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': 'A',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C11#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E1',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C11#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E2',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C11#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E3',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C11#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E4',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C11#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E5',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C11#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E1',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A',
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
                        'c': 'A',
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
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C11#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E2',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C11#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E3',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C11#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E4',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C11#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E5',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E5',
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
                'a': '1E2',
                'b': '1E2',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A',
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
                        'c': 'A',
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
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C11#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E3',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C11#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E4',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E5',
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
                'a': '1E2',
                'b': '1E5',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E4',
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
                'a': '1E3',
                'b': '1E3',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A',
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
                        'c': 'A',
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
                        'c': '1E5',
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
                'a': '1E3',
                'b': '1E4',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E4',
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
                'a': '1E3',
                'b': '1E5',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3',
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
                'a': '1E4',
                'b': '1E4',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A',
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
                        'c': 'A',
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
                        'c': '1E3',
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
                'a': '1E4',
                'b': '1E5',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E2',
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
                'a': '1E5',
                'b': '1E5',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A',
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
                        'c': 'A',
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
                        'c': '1E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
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
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1)
            ],
            [
                Rational(2,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)))
            ],
            [
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11)))
            ],
            [
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)))
            ],
            [
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11)))
            ],
            [
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)))
            ]
        ],
        'classes': [
            ['E'],
            ['C11', 'C1110'],
            ['C112', 'C119'],
            ['C113', 'C118'],
            ['C114', 'C117'],
            ['C115', 'C116']
        ],
        'rows': [['A'], ['1E1', '2E1'], ['1E2', '2E2'], ['1E3', '2E3'], ['1E4', '2E4'], ['1E5', '2E5']]
    },
    'corepresentations': [
        {
            'N': 'rotation/C11#/clebsch_gordan/products/0/couplings/0',
            'case': 'a',
            'irrep': 'A'
        },
        {'case': 'c', 'irrep': '1E1', 'partner': '2E1'},
        {'case': 'c', 'irrep': '1E2', 'partner': '2E2'},
        {'case': 'c', 'irrep': '1E3', 'partner': '2E3'},
        {'case': 'c', 'irrep': '1E4', 'partner': '2E4'},
        {'case': 'c', 'irrep': '1E5', 'partner': '2E5'}
    ],
    'fusion': {
        'corepresentations': ['A', '1E1', '1E2', '1E3', '1E4', '1E5'],
        'products': [
            {'a': 'A', 'b': 'A', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E1', 'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E2', 'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E3', 'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E4', 'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E5', 'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]},
            {
                'a': '1E1',
                'b': '1E1',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E2', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1',
                'b': '1E2',
                'terms': [
                    {'corepresentation': '1E1', 'multiplicity': 1},
                    {'corepresentation': '1E3', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1',
                'b': '1E3',
                'terms': [
                    {'corepresentation': '1E2', 'multiplicity': 1},
                    {'corepresentation': '1E4', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1',
                'b': '1E4',
                'terms': [
                    {'corepresentation': '1E3', 'multiplicity': 1},
                    {'corepresentation': '1E5', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1',
                'b': '1E5',
                'terms': [
                    {'corepresentation': '1E4', 'multiplicity': 1},
                    {'corepresentation': '1E5', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2',
                'b': '1E2',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E4', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2',
                'b': '1E3',
                'terms': [
                    {'corepresentation': '1E1', 'multiplicity': 1},
                    {'corepresentation': '1E5', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2',
                'b': '1E4',
                'terms': [
                    {'corepresentation': '1E2', 'multiplicity': 1},
                    {'corepresentation': '1E5', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2',
                'b': '1E5',
                'terms': [
                    {'corepresentation': '1E3', 'multiplicity': 1},
                    {'corepresentation': '1E4', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3',
                'b': '1E3',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E5', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3',
                'b': '1E4',
                'terms': [
                    {'corepresentation': '1E1', 'multiplicity': 1},
                    {'corepresentation': '1E4', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3',
                'b': '1E5',
                'terms': [
                    {'corepresentation': '1E2', 'multiplicity': 1},
                    {'corepresentation': '1E3', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4',
                'b': '1E4',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E3', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4',
                'b': '1E5',
                'terms': [
                    {'corepresentation': '1E1', 'multiplicity': 1},
                    {'corepresentation': '1E2', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5',
                'b': '1E5',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E1', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/C11#',
        'abstract_type': 'Z_22',
        'alternative_names': [{'source': 'ChenGuLiuWen2013', 'symbol': 'C_11 x Z_2^T'}],
        'centralizer': {'normalizer_index': 2, 'symbol': "C_infh1'"},
        'gap_smallgroup_id': [22, 2],
        'hermann_mauguin': "111'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/C11#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/S22#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/C11#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/S22#'
            }
        },
        'magnetic_type': 'II',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "D_infh1'"},
        'preimage': 'magnetic-double/2C11-1p#',
        'symbol': "C_111'",
        'symmetry_number': 'rotation/C11#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/C11#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '1'}], 'degree': 1}],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            },
            {
                'case': 'c',
                'complete': True,
                'corepresentation': '1E1',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '11,0'},
                            {'e': Rational(1,1), 'exponents': '0,11'}
                        ],
                        'degree': 11
                    },
                    {
                        'components': [{'exponents': '11,0', 'q': [1, 1]}, {'exponents': '0,11', 'q': [-1, 1]}],
                        'degree': 11,
                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                    }
                ],
                'hilbert_series': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
            },
            {
                'case': 'c',
                'complete': True,
                'corepresentation': '1E2',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '11,0'},
                            {'e': Rational(1,1), 'exponents': '0,11'}
                        ],
                        'degree': 11
                    },
                    {
                        'components': [{'exponents': '11,0', 'q': [1, 1]}, {'exponents': '0,11', 'q': [-1, 1]}],
                        'degree': 11,
                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                    }
                ],
                'hilbert_series': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
            },
            {
                'case': 'c',
                'complete': True,
                'corepresentation': '1E3',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '11,0'},
                            {'e': Rational(1,1), 'exponents': '0,11'}
                        ],
                        'degree': 11
                    },
                    {
                        'components': [{'exponents': '11,0', 'q': [1, 1]}, {'exponents': '0,11', 'q': [-1, 1]}],
                        'degree': 11,
                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                    }
                ],
                'hilbert_series': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
            },
            {
                'case': 'c',
                'complete': True,
                'corepresentation': '1E4',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '11,0'},
                            {'e': Rational(1,1), 'exponents': '0,11'}
                        ],
                        'degree': 11
                    },
                    {
                        'components': [{'exponents': '11,0', 'q': [1, 1]}, {'exponents': '0,11', 'q': [-1, 1]}],
                        'degree': 11,
                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                    }
                ],
                'hilbert_series': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
            },
            {
                'case': 'c',
                'complete': True,
                'corepresentation': '1E5',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '11,0'},
                            {'e': Rational(1,1), 'exponents': '0,11'}
                        ],
                        'degree': 11
                    },
                    {
                        'components': [{'exponents': '11,0', 'q': [1, 1]}, {'exponents': '0,11', 'q': [-1, 1]}],
                        'degree': 11,
                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                    }
                ],
                'hilbert_series': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/C11#/subduction_o3/parities/g/table/0/A'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/C11#/subduction_o3/parities/u/table/1/A'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/C11#/subduction_o3/parities/g/table/2/A'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/C11#/subduction_o3/parities/u/table/3/A'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/C11#/subduction_o3/parities/g/table/4/A'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/C11#/subduction_o3/parities/u/table/0/A'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/C11#/subduction_o3/parities/g/table/1/A'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/C11#/subduction_o3/parities/u/table/2/A'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/C11#/subduction_o3/parities/g/table/3/A'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/C11#/subduction_o3/parities/u/table/4/A'
            }
        ],
        'rings': {
            'axial_even': 'rotation/C11#/invariants',
            'axial_odd': 'rotation/S22#/invariants',
            'polar_even': 'rotation/C11#/invariants',
            'polar_odd': 'rotation/S22#/invariants'
        },
        'two_vectors': {
            'counts': [
                {'a': 1, 'b': 1, 'count': 0},
                {'a': 1, 'b': 2, 'count': 4},
                {'a': 1, 'b': 3, 'count': 0},
                {'a': 1, 'b': 4, 'count': 7},
                {'a': 1, 'b': 5, 'count': 0},
                {'a': 2, 'b': 1, 'count': 0},
                {'a': 2, 'b': 2, 'count': 8},
                {'a': 2, 'b': 3, 'count': 0},
                {'a': 2, 'b': 4, 'count': 14},
                {'a': 3, 'b': 1, 'count': 0},
                {'a': 3, 'b': 2, 'count': 10},
                {'a': 3, 'b': 3, 'count': 0},
                {'a': 4, 'b': 1, 'count': 0},
                {'a': 4, 'b': 2, 'count': 14},
                {'a': 5, 'b': 1, 'count': 0}
            ],
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': [
                {'a': 1, 'b': 1, 'basis': []},
                {
                    'a': 1,
                    'b': 2,
                    'basis': [
                        {'0,1,0;0,1,1': Rational(1,1), '1,0,0;1,0,1': Rational(1,1)},
                        {'0,1,0;1,0,1': Rational(-1,1), '1,0,0;0,1,1': Rational(1,1)},
                        {'0,0,1;0,2,0': Rational(1,1), '0,0,1;2,0,0': Rational(1,1)},
                        {'0,0,1;0,0,2': Rational(1,1)}
                    ]
                },
                {'a': 1, 'b': 3, 'basis': []},
                {'a': 2, 'b': 1, 'basis': []},
                'rotation/C11#/invariants/vector_pairs/1/polynomials/4',
                {'a': 3, 'b': 1, 'basis': []}
            ]
        },
        'vector_pairs': [
            {
                'counts': 'rotation/C11#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/C11#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 4},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 7},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 8},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 14},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 10},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 14},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {'0,1,0;0,1,1': Rational(1,1), '1,0,0;1,0,1': Rational(1,1)},
                            {'0,1,0;1,0,1': Rational(-1,1), '1,0,0;0,1,1': Rational(1,1)},
                            {'0,0,1;0,2,0': Rational(1,1), '0,0,1;2,0,0': Rational(1,1)},
                            {'0,0,1;0,0,2': Rational(1,1)}
                        ]
                    },
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/C11#/invariants/vector_pairs/0/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/C11#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/C11#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/S22#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/S22#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/S22#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/S22#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/S22#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': 'rotation/S22#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/C11#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/C11#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 4},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 7},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 8},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 14},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 10},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 14},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['axial_even', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {'0,1,0;0,1,1': Rational(1,1), '1,0,0;1,0,1': Rational(1,1)},
                            {'0,1,0;1,0,1': Rational(-1,1), '1,0,0;0,1,1': Rational(1,1)},
                            {'0,0,1;0,2,0': Rational(1,1), '0,0,1;2,0,0': Rational(1,1)},
                            {'0,0,1;0,0,2': Rational(1,1)}
                        ]
                    },
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/C11#/invariants/vector_pairs/2/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/S22#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/S22#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/C11-1p.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A',
                'operators': {'even': [{'corepresentation': 'A', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'blocks': ['1E1', '2E1'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1E1',
                'operators': {
                    'even': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': '1E2', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 2, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {
                        'electric': [2],
                        'electric-toroidal': [2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 3, 3, 3]},
                    'electric-toroidal': {'count': [1, 1, 3, 3, 3]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1, 11], 'numerator': [1, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 11], 'numerator': [1, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1]},
                    'magnetic': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'blocks': ['1E2', '2E2'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1E2',
                'operators': {
                    'even': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': '1E4', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 4, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 3]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 3]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'blocks': ['1E3', '2E3'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1E3',
                'operators': {
                    'even': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': '1E5', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 5, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'blocks': ['1E4', '2E4'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1E4',
                'operators': {
                    'even': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': '1E3', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 3, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 3, 3]},
                    'electric-toroidal': {'count': [1, 1, 1, 3, 3]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1, 11], 'numerator': [1, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 11], 'numerator': [1, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'blocks': ['1E5', '2E5'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1E5',
                'operators': {
                    'even': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': '1E1', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 1, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {
                        'electric': [1, 2],
                        'electric-toroidal': [1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 3, 3, 3, 3]},
                    'electric-toroidal': {'count': [1, 3, 3, 3, 3]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1, 11], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1]},
                    'electric-toroidal': {'denominator': [1, 11], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1]},
                    'magnetic': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A', 'multiplicity': 2},
                        {'corepresentation': '1E1', 'multiplicity': 1},
                        {'corepresentation': '1E2', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': '1E1', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 4, 6, 6, 6]},
                    'electric-toroidal': {'count': [2, 4, 6, 6, 6]},
                    'magnetic': {'count': [1, 3, 3, 3, 3]},
                    'magnetic-toroidal': {'count': [1, 3, 3, 3, 3]}
                },
                'series': {
                    'electric': {'denominator': [1, 11], 'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 2]},
                    'electric-toroidal': {'denominator': [1, 11], 'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 2]},
                    'magnetic': {'denominator': [1, 11], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1]},
                    'magnetic-toroidal': {'denominator': [1, 11], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A', 'multiplicity': 3},
                        {'corepresentation': '1E1', 'multiplicity': 2},
                        {'corepresentation': '1E2', 'multiplicity': 2},
                        {'corepresentation': '1E3', 'multiplicity': 1},
                        {'corepresentation': '1E4', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A', 'multiplicity': 2},
                        {'corepresentation': '1E1', 'multiplicity': 2},
                        {'corepresentation': '1E2', 'multiplicity': 1},
                        {'corepresentation': '1E3', 'multiplicity': 1}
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
                    'electric': {'count': [3, 7, 11, 13, 15]},
                    'electric-toroidal': {'count': [3, 7, 11, 13, 15]},
                    'magnetic': {'count': [2, 6, 8, 10, 10]},
                    'magnetic-toroidal': {'count': [2, 6, 8, 10, 10]}
                },
                'series': {
                    'electric': {'denominator': [1, 11], 'numerator': [3, 4, 4, 2, 2, 0, 0, 2, 2, 4, 4, 3]},
                    'electric-toroidal': {'denominator': [1, 11], 'numerator': [3, 4, 4, 2, 2, 0, 0, 2, 2, 4, 4, 3]},
                    'magnetic': {'denominator': [1, 11], 'numerator': [2, 4, 2, 2, 0, 0, 0, 0, 2, 2, 4, 2]},
                    'magnetic-toroidal': {'denominator': [1, 11], 'numerator': [2, 4, 2, 2, 0, 0, 0, 0, 2, 2, 4, 2]}
                }
            }
        ]
    },
    'permutation_representations': 'rotation/C11#/permutation_representations',
    'schema': 'point-group-atlas/magnetic/group/1',
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {'1E1': 0, '1E2': 0, '1E3': 0, '1E4': 0, '1E5': 0, 'A': 1},
            {'1E1': 1, '1E2': 0, '1E3': 0, '1E4': 0, '1E5': 0, 'A': 1},
            {'1E1': 1, '1E2': 1, '1E3': 0, '1E4': 0, '1E5': 0, 'A': 1},
            {'1E1': 1, '1E2': 1, '1E3': 1, '1E4': 0, '1E5': 0, 'A': 1},
            {'1E1': 1, '1E2': 1, '1E3': 1, '1E4': 1, '1E5': 0, 'A': 1},
            {'1E1': 1, '1E2': 1, '1E3': 1, '1E4': 1, '1E5': 1, 'A': 1},
            {'1E1': 1, '1E2': 1, '1E3': 1, '1E4': 1, '1E5': 2, 'A': 1}
        ],
        'u': [
            {'1E1': 0, '1E2': 0, '1E3': 0, '1E4': 0, '1E5': 0, 'A': 1},
            {'1E1': 1, '1E2': 0, '1E3': 0, '1E4': 0, '1E5': 0, 'A': 1},
            {'1E1': 1, '1E2': 1, '1E3': 0, '1E4': 0, '1E5': 0, 'A': 1},
            {'1E1': 1, '1E2': 1, '1E3': 1, '1E4': 0, '1E5': 0, 'A': 1},
            {'1E1': 1, '1E2': 1, '1E3': 1, '1E4': 1, '1E5': 0, 'A': 1},
            {'1E1': 1, '1E2': 1, '1E3': 1, '1E4': 1, '1E5': 1, 'A': 1},
            {'1E1': 1, '1E2': 1, '1E3': 1, '1E4': 1, '1E5': 2, 'A': 1}
        ]
    },
    'subduction_o3': 'rotation/C11#/subduction_o3',
    'subgroup_lattice': {
        'nodes': [
            {
                'centralizer': 'n03',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n03',
                'order': 1,
                'record': 'rotation/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n03',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'magnetic_type': 'II',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n03',
                'order': 2,
                'record': 'magnetic/C1-1p#',
                'symbol': "C_11'"
            },
            {
                'centralizer': 'n03',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n02',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n03',
                'order': 11,
                'record': 'rotation/C11#',
                'symbol': 'C_11'
            },
            {
                'centralizer': 'n03',
                'class_size': 1,
                'covers': ['n01', 'n02'],
                'id': 'n03',
                'magnetic_type': 'II',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n03',
                'order': 22,
                'record': 'magnetic/C11-1p#',
                'symbol': "C_111'"
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A',
            'symmetrized_cube': [{'corepresentation': 'A', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1E1',
            'symmetrized_cube': [
                {'corepresentation': '1E1', 'multiplicity': 1},
                {'corepresentation': '1E3', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E2', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1E2',
            'symmetrized_cube': [
                {'corepresentation': '1E2', 'multiplicity': 1},
                {'corepresentation': '1E5', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E4', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1E3',
            'symmetrized_cube': [
                {'corepresentation': '1E2', 'multiplicity': 1},
                {'corepresentation': '1E3', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E5', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1E4',
            'symmetrized_cube': [
                {'corepresentation': '1E1', 'multiplicity': 1},
                {'corepresentation': '1E4', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E3', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1E5',
            'symmetrized_cube': [
                {'corepresentation': '1E4', 'multiplicity': 1},
                {'corepresentation': '1E5', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E1', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/C11#/character_table/irreps',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A',
            'series': {
                'axial_even': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 8, '2,2': 18, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 4, '1,3': 14, '2,1': 4, '2,2': 18, '3,1': 14},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 4, '1,3': 14, '2,1': 4, '2,2': 18, '3,1': 14},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 8, '1,3': 6, '2,1': 4, '2,2': 18, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1',
            'series': {
                'axial_even': {'denominator': [1, 2, 11], 'numerator': [1, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 2, 0, 0, 0, 0, 0, 2, 0, 1, 1]
                },
                'polar_even': {'denominator': [1, 2, 11], 'numerator': [1, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 2, 0, 0, 0, 0, 0, 2, 0, 1, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 10, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 10, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E2',
            'series': {
                'axial_even': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 2, 0, 0, 0, 2, 0, 0, 2, 2, 0, 0, 0, 2, 0, 2, 0, 0, 0, 1, 1]
                },
                'polar_even': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 2, 0, 0, 0, 2, 0, 0, 2, 2, 0, 0, 0, 2, 0, 2, 0, 0, 0, 1, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E3',
            'series': {
                'axial_even': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 0, 4, 0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 0, 2, 0, 0, 0, 1, 1]
                },
                'polar_even': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 0, 4, 0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 0, 2, 0, 0, 0, 1, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 6, '2,2': 12, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 10, '2,1': 4, '2,2': 12, '3,1': 10},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 10, '2,1': 4, '2,2': 12, '3,1': 10},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 6, '1,3': 6, '2,1': 4, '2,2': 12, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E4',
            'series': {
                'axial_even': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 2, 0, 0, 0, 2, 0, 0, 2, 2, 0, 2, 0, 0, 0, 0, 0, 2, 0, 1, 1]
                },
                'polar_even': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 2, 0, 0, 0, 2, 0, 0, 2, 2, 0, 2, 0, 0, 0, 0, 0, 2, 0, 1, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 12, '2,2': 20, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 4, '1,3': 16, '2,1': 4, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 4, '1,3': 16, '2,1': 4, '2,2': 20, '3,1': 16},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 4, '2,2': 20, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E5',
            'series': {
                'axial_even': {'denominator': [1, 2, 11], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1]},
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1]
                },
                'polar_even': {'denominator': [1, 2, 11], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 7, '1,2': 12, '1,3': 16, '2,1': 20, '2,2': 38, '3,1': 16},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 12, '1,3': 30, '2,1': 12, '2,2': 38, '3,1': 30},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 12, '1,2': 12, '1,3': 30, '2,1': 12, '2,2': 38, '3,1': 30},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 20, '1,3': 16, '2,1': 12, '2,2': 38, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [1, 2, 11], 'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 2]},
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [2, 3, 4, 0, 0, 0, 0, 0, 0, 0, 4, 4, 6, 2, 2, 0, 0, 0, 0, 0, 2, 2, 4, 1]
                },
                'polar_even': {'denominator': [1, 2, 11], 'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 2]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [2, 3, 4, 0, 0, 0, 0, 0, 0, 0, 4, 4, 6, 2, 2, 0, 0, 0, 0, 0, 2, 2, 4, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 16, '1,2': 30, '1,3': 44, '2,1': 38, '2,2': 74, '3,1': 44},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 21, '1,2': 30, '1,3': 60, '2,1': 30, '2,2': 74, '3,1': 60},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 21, '1,2': 30, '1,3': 60, '2,1': 30, '2,2': 74, '3,1': 60},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 16, '1,2': 38, '1,3': 44, '2,1': 30, '2,2': 74, '3,1': 44},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 11], 'numerator': [3, 4, 4, 2, 2, 0, 0, 2, 2, 4, 4, 3]},
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [3, 6, 8, 4, 4, 0, 0, 0, 4, 4, 8, 8, 10, 6, 6, 2, 2, 0, 2, 2, 6, 6, 7, 2]
                },
                'polar_even': {'denominator': [1, 2, 11], 'numerator': [3, 4, 4, 2, 2, 0, 0, 2, 2, 4, 4, 3]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [3, 6, 8, 4, 4, 0, 0, 0, 4, 4, 8, 8, 10, 6, 6, 2, 2, 0, 2, 2, 6, 6, 7, 2]
                }
            }
        }
    ]
}
