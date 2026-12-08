# D8h-D4h (D_8h(D_4h)): data/json/D8h-D4h.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['A1g', 'A2g', 'B1g', 'E1g', 'A1u', 'A2u', 'B1u', 'E1u'],
        'kind': 'table',
        'products': [
            {
                'a': 'A1g',
                'b': 'A1g',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'A2g',
                'couplings': [
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'B1g',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E1g',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'A1u',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'A2u',
                'couplings': [
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'A2g',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'B1g',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'B1g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E1g',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'A1u',
                'couplings': [
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'A2u',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'B1u',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'B1u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'B1g',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1g',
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
                        'c': 'A1g',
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
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2g',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E1g',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E1g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'E1g',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': Rational(1,1), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'A1u',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'A2u',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'B1u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'B1u',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1u',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A1u',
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
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2u',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2u',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E1u',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E1u',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'E1u',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': Rational(1,1), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E1g',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': 'A1g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(4,1),
                        'c': 'A2g',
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
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/34/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'A1u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'A2u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'B1u',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E1u',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 2, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(-1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'E1u',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1},
                                    {'e': Rational(1,1), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': Rational(1,1), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E1u',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': 'A1u',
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
                        'c': 'A2u',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/39/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'A1u',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'A2u',
                'couplings': [
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'A2u',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'B1u',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'B1g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'B1u',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1g',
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
                        'c': 'A1g',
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
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2g',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E1u',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E1g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(-1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'E1g',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': Rational(1,1), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': Rational(1,1), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E1u',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': 'A1g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(4,1),
                        'c': 'A2g',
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
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D4h#/clebsch_gordan/products/54/couplings/2',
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
                Rational(1,1),
                Rational(1,1),
                Rational(1,1)
            ],
            [
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                Rational(2,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1)
            ],
            [
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1)
            ]
        ],
        'classes': [['E'], ['C4'], ['C2'], ['C2p', 'C2pp'], ['i'], ['sh'], ['S4'], ['sv', 'sd']],
        'rows': [['A1g'], ['A2g'], ['B1g', 'B2g'], ['E1g'], ['A1u'], ['A2u'], ['B1u', 'B2u'], ['E1u']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A1g'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A2g'
        },
        {'case': 'c', 'indicator': 0, 'irrep': 'B1g', 'partner': 'B2g'},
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
            'irrep': 'E1g'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A1u'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A2u'
        },
        {'case': 'c', 'indicator': 0, 'irrep': 'B1u', 'partner': 'B2u'},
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
            'irrep': 'E1u'
        }
    ],
    'frame': {
        'matrix': [
            [Rational(1,1), Rational(0,1), Rational(0,1)],
            [Rational(0,1), Rational(1,1), Rational(0,1)],
            [Rational(0,1), Rational(0,1), Rational(1,1)]
        ],
        'node': 'n33'
    },
    'fusion': {
        'corepresentations': ['A1g', 'A2g', 'B1g', 'E1g', 'A1u', 'A2u', 'B1u', 'E1u'],
        'products': [
            {'a': 'A1g', 'b': 'A1g', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A2g', 'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'B1g', 'terms': [{'corepresentation': 'B1g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E1g', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A1u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A2u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'B1u', 'terms': [{'corepresentation': 'B1u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A2g', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'B1g', 'terms': [{'corepresentation': 'B1g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E1g', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A1u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A2u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'B1u', 'terms': [{'corepresentation': 'B1u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {
                'a': 'B1g',
                'b': 'B1g',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 2},
                    {'corepresentation': 'A2g', 'multiplicity': 2}
                ]
            },
            {'a': 'B1g', 'b': 'E1g', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 2}]},
            {'a': 'B1g', 'b': 'A1u', 'terms': [{'corepresentation': 'B1u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'A2u', 'terms': [{'corepresentation': 'B1u', 'multiplicity': 1}]},
            {
                'a': 'B1g',
                'b': 'B1u',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 2},
                    {'corepresentation': 'A2u', 'multiplicity': 2}
                ]
            },
            {'a': 'B1g', 'b': 'E1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 2}]},
            {
                'a': 'E1g',
                'b': 'E1g',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'B1g', 'multiplicity': 1}
                ]
            },
            {'a': 'E1g', 'b': 'A1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'E1g', 'b': 'A2u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'E1g', 'b': 'B1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 2}]},
            {
                'a': 'E1g',
                'b': 'E1u',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'B1u', 'multiplicity': 1}
                ]
            },
            {'a': 'A1u', 'b': 'A1u', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A1u', 'b': 'A2u', 'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]},
            {'a': 'A1u', 'b': 'B1u', 'terms': [{'corepresentation': 'B1g', 'multiplicity': 1}]},
            {'a': 'A1u', 'b': 'E1u', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'A2u', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'B1u', 'terms': [{'corepresentation': 'B1g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'E1u', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {
                'a': 'B1u',
                'b': 'B1u',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 2},
                    {'corepresentation': 'A2g', 'multiplicity': 2}
                ]
            },
            {'a': 'B1u', 'b': 'E1u', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 2}]},
            {
                'a': 'E1u',
                'b': 'E1u',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'B1g', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/D8h#',
        'H': 'rotation/D4h#',
        'abstract_type': 'rotation/D8h#/group/abstract_type',
        'allowed_properties': [
            {
                'irrep': 'B1g',
                'jahn': 'aV4',
                'properties': ['the imaginary part of the third-order susceptibility'],
                'spaces': ['polar-2', 'axial-1', 'electrogyration', 'electrogyration', 'photoelastic']
            },
            {
                'irrep': 'B1g',
                'jahn': 'aV2[V2]',
                'properties': [
                    'the imaginary part of second-harmonic generation induced by an electric field'
                ],
                'spaces': ['electrogyration', 'photoelastic']
            },
            {
                'irrep': 'B1g',
                'jahn': 'aV[V3]',
                'properties': ['the imaginary part of third-harmonic generation'],
                'spaces': ['third-harmonic']
            }
        ],
        'antiunitary_character': 'B1g',
        'centralizer': {'normalizer_index': 8, 'symbol': "C_2h1'"},
        'gap_smallgroup_id': 'rotation/D8h#/group/gap_smallgroup_id',
        'hermann_mauguin': "8'/mmm'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D8#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D4d#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D8h#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D8h#'
            }
        },
        'magnetic_type': 'III',
        'node': 'n33',
        'normalizer': {'index': 2, 'symbol': "D_8h1'"},
        'preimage': 'magnetic-double/2D8h-D4h#',
        'symbol': 'D_8h(D_4h)',
        'symmetry_number': 'rotation/D8h#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/D8h#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A1g',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '1'}], 'degree': 1}],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A2g',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'c',
                'complete': True,
                'corepresentation': 'B1g',
                'dim': 2,
                'generators': [
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '2,0'},
                            {'e': Rational(1,1), 'exponents': '0,2'}
                        ],
                        'degree': 2
                    },
                    {
                        'components': [{'exponents': '2,0', 'q': [1, 1]}, {'exponents': '0,2', 'q': [-1, 1]}],
                        'degree': 2,
                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                    }
                ],
                'hilbert_series': {'denominator': [2, 2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E1g',
                'dim': 2,
                'generators': [
                    {
                        'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'exponents': '1,1'}],
                        'degree': 2
                    },
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '4,0'},
                            {'e': Rational(1,1), 'exponents': '0,4'}
                        ],
                        'degree': 4
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D4h#/subduction_unitary/levels/0/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D4h#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A1u',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A2u',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'c',
                'complete': True,
                'corepresentation': 'B1u',
                'dim': 2,
                'generators': [
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '2,0'},
                            {'e': Rational(1,1), 'exponents': '0,2'}
                        ],
                        'degree': 2
                    },
                    {
                        'components': [{'exponents': '2,0', 'q': [1, 1]}, {'exponents': '0,2', 'q': [-1, 1]}],
                        'degree': 2,
                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                    }
                ],
                'hilbert_series': {'denominator': [2, 2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E1u',
                'dim': 2,
                'generators': [
                    {
                        'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'exponents': '1,1'}],
                        'degree': 2
                    },
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '4,0'},
                            {'e': Rational(1,1), 'exponents': '0,4'}
                        ],
                        'degree': 4
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D4h#/subduction_unitary/levels/1/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D4h#/subduction_unitary/levels/1/symmetric/generating_function/numerators/0/coefficients'
                }
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/g/table/0/A1g'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/u/table/1/A1g'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/g/table/2/A1g'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/u/table/3/A1g'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/g/table/4/A1g'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/u/table/0/A1g'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/g/table/1/A1g'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/u/table/2/A1g'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/g/table/3/A1g'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/u/table/4/A1g'
            },
            {
                'J': 0,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/g/table/0/B1g'
            },
            {
                'J': 1,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/u/table/1/B1g'
            },
            {
                'J': 2,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/g/table/2/B1g'
            },
            {
                'J': 3,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/u/table/3/B1g'
            },
            {
                'J': 4,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/g/table/4/B1g'
            },
            {
                'J': 0,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/u/table/0/B1g'
            },
            {
                'J': 1,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/g/table/1/B1g'
            },
            {
                'J': 2,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/u/table/2/B1g'
            },
            {
                'J': 3,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/g/table/3/B1g'
            },
            {
                'J': 4,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/u/table/4/B1g'
            }
        ],
        'rings': {
            'axial_even': 'rotation/D8#/invariants',
            'axial_odd': 'rotation/D4d#/invariants',
            'polar_even': 'rotation/D8h#/invariants',
            'polar_odd': 'rotation/D8h#/invariants'
        },
        'two_vectors': {
            'counts': [
                {'a': 1, 'b': 1, 'count': 0},
                {'a': 1, 'b': 2, 'count': 0},
                {'a': 1, 'b': 3, 'count': 0},
                {'a': 1, 'b': 4, 'count': 0},
                {'a': 1, 'b': 5, 'count': 0},
                {'a': 2, 'b': 1, 'count': 0},
                {'a': 2, 'b': 2, 'count': 6},
                {'a': 2, 'b': 3, 'count': 2},
                {'a': 2, 'b': 4, 'count': 10},
                {'a': 3, 'b': 1, 'count': 0},
                {'a': 3, 'b': 2, 'count': 0},
                {'a': 3, 'b': 3, 'count': 0},
                {'a': 4, 'b': 1, 'count': 2},
                {'a': 4, 'b': 2, 'count': 10},
                {'a': 5, 'b': 1, 'count': 0}
            ],
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': [
                {'a': 1, 'b': 1, 'basis': []},
                {'a': 1, 'b': 2, 'basis': []},
                {'a': 1, 'b': 3, 'basis': []},
                {'a': 2, 'b': 1, 'basis': []},
                'rotation/D8h#/invariants/vector_pairs/1/polynomials/4',
                {'a': 3, 'b': 1, 'basis': []}
            ]
        },
        'vector_pairs': [
            {
                'counts': 'rotation/D8h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/D8h#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 1},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 4},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 1},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 5},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 4}
                ],
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {'a': 1, 'b': 2, 'basis': []},
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {
                                '0,1,0;0,3,0': Rational(1,1),
                                '0,1,0;2,1,0': Rational(-3,1),
                                '1,0,0;1,2,0': Rational(-3,1),
                                '1,0,0;3,0,0': Rational(1,1)
                            }
                        ]
                    },
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/D8h#/invariants/vector_pairs/0/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {
                                '0,3,0;0,1,0': Rational(1,1),
                                '1,2,0;1,0,0': Rational(-3,1),
                                '2,1,0;0,1,0': Rational(-3,1),
                                '3,0,0;1,0,0': Rational(1,1)
                            }
                        ]
                    }
                ]
            },
            {
                'counts': 'rotation/D8h#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/D8h#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/D8h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/D8h#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/D8h#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/D8h#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 2},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 2},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {'a': 1, 'b': 2, 'basis': []},
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/D8h#/invariants/vector_pairs/1/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D8h#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/D8h#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 1},
                    {'a': 1, 'b': 3, 'count': 1},
                    {'a': 1, 'b': 4, 'count': 2},
                    {'a': 1, 'b': 5, 'count': 4},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 2},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 1},
                    {'a': 3, 'b': 2, 'count': 3},
                    {'a': 3, 'b': 3, 'count': 5},
                    {'a': 4, 'b': 1, 'count': 2},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 4}
                ],
                'kinds': ['axial_even', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [{'0,1,0;1,0,1': Rational(-1,1), '1,0,0;0,1,1': Rational(1,1)}]
                    },
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {
                                '0,1,0;0,3,0': Rational(1,1),
                                '0,1,0;2,1,0': Rational(-3,1),
                                '1,0,0;1,2,0': Rational(-3,1),
                                '1,0,0;3,0,0': Rational(1,1)
                            }
                        ]
                    },
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/D8h#/invariants/vector_pairs/2/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {
                                '0,3,0;0,1,0': Rational(1,1),
                                '1,2,0;1,0,0': Rational(-3,1),
                                '2,1,0;0,1,0': Rational(-3,1),
                                '3,0,0;1,0,0': Rational(1,1)
                            }
                        ]
                    }
                ]
            },
            {
                'counts': 'rotation/D4d#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/D4d#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/D8h-D4h.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A1g',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A2g',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'blocks': ['B1g', 'B2g'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': 'B1g',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'B1g', 'multiplicity': 1},
                        {'irrep': 'B2g', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'dipolar': 2,
                    'first_rank_splitting': {'even': 4, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 2,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 4]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 0, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1, 0, 0, 0, 3]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 3, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 2, 0, 0, 0, 1, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [1, 0, 0, 0, 1, 0, 0, 0, 2]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E1g',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'B2g', 'multiplicity': 1},
                        {'irrep': 'E2g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [2], 'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A1u',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A2u',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'blocks': ['B1u', 'B2u'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': 'B1u',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'B1g', 'multiplicity': 1},
                        {'irrep': 'B2g', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'dipolar': 2,
                    'first_rank_splitting': {'even': 4, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 2,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 4]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 0, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1, 0, 0, 0, 3]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 3, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 2, 0, 0, 0, 1, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [1, 0, 0, 0, 1, 0, 0, 0, 2]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E1u',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'B2g', 'multiplicity': 1},
                        {'irrep': 'E2g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [2], 'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 1]}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 2},
                        {'irrep': 'B2g', 'multiplicity': 1},
                        {'irrep': 'E1g', 'multiplicity': 1},
                        {'irrep': 'E2g', 'multiplicity': 1},
                        {'irrep': 'E3g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 0, 4, 0, 6]},
                    'electric-toroidal': {'count': [0, 1, 0, 3, 0]},
                    'magnetic': {'count': [0, 2, 0, 4, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 2, 0, 5]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [2, 0, 2, 0, 2, 0, 2, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 1, 0, 2, 0, 2, 0, 2, 0, 2]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 2, 0, 2, 0, 3, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 2, 0, 3, 0, 2, 0, 2]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 3},
                        {'irrep': 'B1g', 'multiplicity': 1},
                        {'irrep': 'B2g', 'multiplicity': 3},
                        {'irrep': 'E1g', 'multiplicity': 3},
                        {'irrep': 'E2g', 'multiplicity': 3},
                        {'irrep': 'E3g', 'multiplicity': 3}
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
                    'electric': {'count': [3, 0, 9, 0, 16]},
                    'electric-toroidal': {'count': [0, 3, 0, 9, 0]},
                    'magnetic': {'count': [0, 6, 0, 12, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 7, 0, 13]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [3, 0, 6, 0, 7, 0, 6, 0, 3]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 3, 0, 6, 0, 7, 0, 6, 0, 3]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 6, 0, 6, 0, 6, 0, 6, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [1, 0, 6, 0, 6, 0, 6, 0, 6]}
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': 'B1g',
            'terms': [
                {'irrep': 'A1g', 'multiplicity': 1},
                {'irrep': 'B1g', 'multiplicity': 1},
                {'irrep': 'B2g', 'multiplicity': 2}
            ]
        },
        {
            'corepresentation': 'E1g',
            'terms': [
                {'irrep': 'A1g', 'multiplicity': 1},
                {'irrep': 'B2g', 'multiplicity': 1},
                {'irrep': 'E2g', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': 'B1u',
            'terms': [
                {'irrep': 'A1g', 'multiplicity': 1},
                {'irrep': 'B1g', 'multiplicity': 1},
                {'irrep': 'B2g', 'multiplicity': 2}
            ]
        },
        {
            'corepresentation': 'E1u',
            'terms': [
                {'irrep': 'A1g', 'multiplicity': 1},
                {'irrep': 'B2g', 'multiplicity': 1},
                {'irrep': 'E2g', 'multiplicity': 1}
            ]
        }
    ],
    'orbifold': {
        'G': 'rotation/D8h#/orbifold',
        'H': 'rotation/D4h#/orbifold',
        'images': {
            'axial_even': 'rotation/D8#/orbifold',
            'axial_odd': 'rotation/D4d#/orbifold',
            'polar_even': 'rotation/D8h#/orbifold',
            'polar_odd': 'rotation/D8h#/orbifold'
        }
    },
    'permutation_representations': 'rotation/D8h#/permutation_representations',
    'representative': 1,
    'schema': 'point-group-atlas/magnetic/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'C8', 'elements': [1, 2], 'sign': -1},
        {'class': 'C4', 'elements': [3, 4], 'sign': 1},
        {'class': 'C83', 'elements': [5, 6], 'sign': -1},
        {'class': 'C2', 'elements': [7], 'sign': 1},
        {'class': 'C2p', 'elements': [8, 9, 10, 11], 'sign': 1},
        {'class': 'C2pp', 'elements': [12, 13, 14, 15], 'sign': -1},
        {'class': 'i', 'elements': [16], 'sign': 1},
        {'class': 'sh', 'elements': [17], 'sign': 1},
        {'class': 'S8', 'elements': [18, 19], 'sign': -1},
        {'class': 'S4', 'elements': [20, 21], 'sign': 1},
        {'class': 'S83', 'elements': [22, 23], 'sign': -1},
        {'class': 'sv', 'elements': [24, 25, 26, 27], 'sign': 1},
        {'class': 'sd', 'elements': [28, 29, 30, 31], 'sign': -1}
    ],
    'splitting': [
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A1g',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'A1g',
            'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A2g',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'A2g',
            'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A1g',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'B1g',
            'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A2g',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'B2g',
            'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1g',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E1g',
            'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(2,1),
                    'copy': 1,
                    'corepresentation': 'B1g',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]},
                        {
                            'mu': 2,
                            'terms': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'E2g',
            'terms': [{'corepresentation': 'B1g', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1g',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E3g',
            'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A1u',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'A1u',
            'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A2u',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'A2u',
            'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A1u',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'B1u',
            'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A2u',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'B2u',
            'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1u',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E1u',
            'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(2,1),
                    'copy': 1,
                    'corepresentation': 'B1u',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]},
                        {
                            'mu': 2,
                            'terms': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'E2u',
            'terms': [{'corepresentation': 'B1u', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1u',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E3u',
            'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'J_max': 10,
            'J_min': 0,
            'block_count': 76,
            'blocks': [
                {
                    'J': 0,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'corepresentation': 'B1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [-1, 1]}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'corepresentation': 'B1u',
                    'dim': 2,
                    'from': {'irrep': 'E2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(-1,1), 'm': -2}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E3u', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'm': 3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'm': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'B1g', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'A2g',
                    'dim': 1,
                    'from': {'irrep': 'B2g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'B1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [-1, 1]}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E3g', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'm': 3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'm': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'A1u',
                    'dim': 1,
                    'from': {'irrep': 'B1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'B2u', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'B1u',
                    'dim': 2,
                    'from': {'irrep': 'E2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(-1,1), 'm': -2}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E3u', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'm': 3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'm': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E3u', 'kappa': 2},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'm': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'm': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'B1g', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A2g',
                    'dim': 1,
                    'from': {'irrep': 'B2g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'B1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [-1, 1]}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'B1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E3g', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'm': 3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'm': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E3g', 'kappa': 2},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'm': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'm': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A1u',
                    'dim': 1,
                    'from': {'irrep': 'B1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'B2u', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'B1u',
                    'dim': 2,
                    'from': {'irrep': 'E2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(-1,1), 'm': -2}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'B1u',
                    'dim': 2,
                    'from': {'irrep': 'E2u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(-1,1), 'm': -6}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [1, 1]}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'm': 7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'm': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E3u', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'm': 3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'm': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E3u', 'kappa': 2},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'm': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'm': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'B1g', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A2g',
                    'dim': 1,
                    'from': {'irrep': 'A2g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': 8, 'q': [1, 1]}, {'m': -8, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A2g',
                    'dim': 1,
                    'from': {'irrep': 'B2g', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'B1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [-1, 1]}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'B1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'm': 7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'm': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E3g', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'm': 3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'm': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E3g', 'kappa': 2},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'm': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'm': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A1u',
                    'dim': 1,
                    'from': {'irrep': 'A1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': 8, 'q': [1, 1]}, {'m': -8, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A1u',
                    'dim': 1,
                    'from': {'irrep': 'B1u', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'B2u', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'B1u',
                    'dim': 2,
                    'from': {'irrep': 'E2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(-1,1), 'm': -2}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'B1u',
                    'dim': 2,
                    'from': {'irrep': 'E2u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(-1,1), 'm': -6}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [1, 1]}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'm': 7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'm': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E1u', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'm': -9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'm': 9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E3u', 'kappa': 1},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'm': 3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'm': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E3u', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'm': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'm': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'B1g', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A2g',
                    'dim': 1,
                    'from': {'irrep': 'A2g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': 8, 'q': [1, 1]}, {'m': -8, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A2g',
                    'dim': 1,
                    'from': {'irrep': 'B2g', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'B1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [-1, 1]}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'B1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'B1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 10}, {'e': Rational(1,1), 'm': -10}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': 10, 'q': [1, 1]}, {'m': -10, 'q': [-1, 1]}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'm': 7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'm': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E1g', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,16))), 'm': -9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,16))), 'm': 9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E3g', 'kappa': 1},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'm': 3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'm': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E3g', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,16))), 'm': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,16))), 'm': 5}],
                            'mu': 2
                        }
                    ]
                }
            ],
            'vector_count': 121
        },
        'from': 'rotation/D8h#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {'A1g': 1, 'A1u': 0, 'A2g': 0, 'A2u': 0, 'B1g': 0, 'B1u': 0, 'E1g': 0, 'E1u': 0},
            {'A1g': 0, 'A1u': 0, 'A2g': 1, 'A2u': 0, 'B1g': 0, 'B1u': 0, 'E1g': 1, 'E1u': 0},
            {'A1g': 1, 'A1u': 0, 'A2g': 0, 'A2u': 0, 'B1g': 1, 'B1u': 0, 'E1g': 1, 'E1u': 0},
            {'A1g': 0, 'A1u': 0, 'A2g': 1, 'A2u': 0, 'B1g': 1, 'B1u': 0, 'E1g': 2, 'E1u': 0},
            {'A1g': 2, 'A1u': 0, 'A2g': 1, 'A2u': 0, 'B1g': 1, 'B1u': 0, 'E1g': 2, 'E1u': 0},
            {'A1g': 1, 'A1u': 0, 'A2g': 2, 'A2u': 0, 'B1g': 1, 'B1u': 0, 'E1g': 3, 'E1u': 0},
            {'A1g': 2, 'A1u': 0, 'A2g': 1, 'A2u': 0, 'B1g': 2, 'B1u': 0, 'E1g': 3, 'E1u': 0}
        ],
        'u': [
            {'A1g': 0, 'A1u': 1, 'A2g': 0, 'A2u': 0, 'B1g': 0, 'B1u': 0, 'E1g': 0, 'E1u': 0},
            {'A1g': 0, 'A1u': 0, 'A2g': 0, 'A2u': 1, 'B1g': 0, 'B1u': 0, 'E1g': 0, 'E1u': 1},
            {'A1g': 0, 'A1u': 1, 'A2g': 0, 'A2u': 0, 'B1g': 0, 'B1u': 1, 'E1g': 0, 'E1u': 1},
            {'A1g': 0, 'A1u': 0, 'A2g': 0, 'A2u': 1, 'B1g': 0, 'B1u': 1, 'E1g': 0, 'E1u': 2},
            {'A1g': 0, 'A1u': 2, 'A2g': 0, 'A2u': 1, 'B1g': 0, 'B1u': 1, 'E1g': 0, 'E1u': 2},
            {'A1g': 0, 'A1u': 1, 'A2g': 0, 'A2u': 2, 'B1g': 0, 'B1u': 1, 'E1g': 0, 'E1u': 3},
            {'A1g': 0, 'A1u': 2, 'A2g': 0, 'A2u': 1, 'B1g': 0, 'B1u': 2, 'E1g': 0, 'E1u': 3}
        ]
    },
    'subduction_o3': 'rotation/D4h#/subduction_o3',
    'subgroup_lattice': {
        'lattice': 'rotation/D8h#/subgroup_lattice',
        'nodes': [
            {'magnetic_type': 'I', 'node': 'n00', 'record': 'rotation/C1#', 'symbol': 'C_1'},
            {'magnetic_type': 'I', 'node': 'n01', 'record': 'rotation/C2#', 'symbol': 'C_2'},
            {'magnetic_type': 'I', 'node': 'n02', 'record': 'rotation/C2#', 'symbol': 'C_2'},
            {
                'magnetic_type': 'III',
                'node': 'n03',
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {'magnetic_type': 'I', 'node': 'n04', 'record': 'rotation/S2#', 'symbol': 'S_2'},
            {'magnetic_type': 'I', 'node': 'n05', 'record': 'rotation/C1v#', 'symbol': 'C_1v'},
            {'magnetic_type': 'I', 'node': 'n06', 'record': 'rotation/C1v#', 'symbol': 'C_1v'},
            {
                'magnetic_type': 'III',
                'node': 'n07',
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {'magnetic_type': 'I', 'node': 'n08', 'record': 'rotation/C4#', 'symbol': 'C_4'},
            {'magnetic_type': 'I', 'node': 'n09', 'record': 'rotation/D2#', 'symbol': 'D_2'},
            {
                'magnetic_type': 'III',
                'node': 'n10',
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {'magnetic_type': 'I', 'node': 'n11', 'record': 'rotation/C2h#', 'symbol': 'C_2h'},
            {'magnetic_type': 'I', 'node': 'n12', 'record': 'rotation/S4#', 'symbol': 'S_4'},
            {'magnetic_type': 'I', 'node': 'n13', 'record': 'rotation/C2v#', 'symbol': 'C_2v'},
            {
                'magnetic_type': 'III',
                'node': 'n14',
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {'magnetic_type': 'I', 'node': 'n15', 'record': 'rotation/C2h#', 'symbol': 'C_2h'},
            {'magnetic_type': 'I', 'node': 'n16', 'record': 'rotation/C2v#', 'symbol': 'C_2v'},
            {
                'magnetic_type': 'III',
                'node': 'n17',
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n18',
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n19',
                'record': 'magnetic/C8-C4#',
                'symbol': 'C_8(C_4)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {'magnetic_type': 'I', 'node': 'n20', 'record': 'rotation/D4#', 'symbol': 'D_4'},
            {
                'magnetic_type': 'III',
                'node': 'n21',
                'record': 'magnetic/D4-C4#',
                'symbol': 'D_4(C_4)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {'magnetic_type': 'I', 'node': 'n22', 'record': 'rotation/C4h#', 'symbol': 'C_4h'},
            {
                'magnetic_type': 'III',
                'node': 'n23',
                'record': 'magnetic/S8-C4#',
                'symbol': 'S_8(C_4)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {'magnetic_type': 'I', 'node': 'n24', 'record': 'rotation/C4v#', 'symbol': 'C_4v'},
            {
                'magnetic_type': 'III',
                'node': 'n25',
                'record': 'magnetic/C4v-C4#',
                'symbol': 'C_4v(C_4)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {'magnetic_type': 'I', 'node': 'n26', 'record': 'rotation/D2h#', 'symbol': 'D_2h'},
            {'magnetic_type': 'I', 'node': 'n27', 'record': 'rotation/D2d#', 'symbol': 'D_2d'},
            {
                'magnetic_type': 'III',
                'node': 'n28',
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'member': 0, 'node': 'n11'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n29',
                'record': 'magnetic/D2d-S4#',
                'symbol': 'D_2d(S_4)',
                'unitary': {'member': 0, 'node': 'n12'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n30',
                'record': 'magnetic/D8-D4#',
                'symbol': 'D_8(D_4)',
                'unitary': {'member': 0, 'node': 'n20'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n31',
                'record': 'magnetic/C8h-C4h#',
                'symbol': 'C_8h(C_4h)',
                'unitary': {'member': 0, 'node': 'n22'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n32',
                'record': 'magnetic/C8v-C4v#',
                'symbol': 'C_8v(C_4v)',
                'unitary': {'member': 0, 'node': 'n24'}
            },
            {'magnetic_type': 'I', 'node': 'n33', 'record': 'rotation/D4h#', 'symbol': 'D_4h'},
            {
                'magnetic_type': 'III',
                'node': 'n34',
                'record': 'magnetic/D4d-D4#',
                'symbol': 'D_4d(D_4)',
                'unitary': {'member': 0, 'node': 'n20'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n35',
                'record': 'magnetic/D4h-C4h#',
                'symbol': 'D_4h(C_4h)',
                'unitary': {'member': 0, 'node': 'n22'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n36',
                'record': 'magnetic/D4d-C4v#',
                'symbol': 'D_4d(C_4v)',
                'unitary': {'member': 0, 'node': 'n24'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n37',
                'record': 'magnetic/D8h-D4h#',
                'symbol': 'D_8h(D_4h)',
                'unitary': {'member': 0, 'node': 'n33'}
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A1g',
            'symmetrized_cube': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A2g',
            'symmetrized_cube': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'B1g',
            'symmetrized_cube': [{'corepresentation': 'B1g', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 2},
                {'corepresentation': 'A2g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'E1g',
            'symmetrized_cube': [{'corepresentation': 'E1g', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'B1g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A1u',
            'symmetrized_cube': [{'corepresentation': 'A1u', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A2u',
            'symmetrized_cube': [{'corepresentation': 'A2u', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'B1u',
            'symmetrized_cube': [{'corepresentation': 'B1u', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 2},
                {'corepresentation': 'A2g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'E1u',
            'symmetrized_cube': [{'corepresentation': 'E1u', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'B1g', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/D4h#/character_table/irreps',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 1, '2,1': 0, '2,2': 6, '3,1': 1},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1g',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 1, '2,1': 0, '2,2': 6, '3,1': 1},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A2g',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 7, '1,3': 0, '2,1': 0, '2,2': 9, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 7, '2,1': 7, '2,2': 9, '3,1': 7},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 7, '2,2': 9, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 0, '1,3': 9, '2,1': 0, '2,2': 9, '3,1': 9},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'B1g',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 3, 3, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1, 2, 0, 0, 3, 1, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 3]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 3]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 5, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 9, '2,1': 5, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 5, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 12, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1g',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 1, '2,1': 0, '2,2': 6, '3,1': 1},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1u',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 1, '2,1': 0, '2,2': 6, '3,1': 1},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A2u',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 7, '1,3': 0, '2,1': 0, '2,2': 9, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 7, '2,1': 7, '2,2': 9, '3,1': 7},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 7, '2,2': 9, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 0, '1,3': 9, '2,1': 0, '2,2': 9, '3,1': 9},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'B1u',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 3, 3, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1, 2, 0, 0, 3, 1, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 3]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 3]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 5, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 9, '2,1': 5, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 5, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 12, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1u',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 10, '1,3': 0, '2,1': 0, '2,2': 26, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 10, '1,3': 20, '2,1': 10, '2,2': 26, '3,1': 20},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 10, '2,2': 26, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 0, '1,3': 15, '2,1': 0, '2,2': 26, '3,1': 15},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [2, 1, 2, 2, 2, 2, 2, 2, 1, 2]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [2, 0, 2, 0, 2, 1, 1, 1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [2, 0, 2, 0, 2, 0, 2, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [2, 0, 2, 0, 2, 0, 2, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 31, '1,3': 0, '2,1': 0, '2,2': 61, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 15, '1,2': 31, '1,3': 49, '2,1': 31, '2,2': 61, '3,1': 49},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 31, '2,2': 61, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 14, '1,2': 0, '1,3': 46, '2,1': 0, '2,2': 61, '3,1': 46},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 8], 'numerator': [3, 0, 6, 0, 7, 0, 6, 0, 3]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [3, 3, 3, 3, 4, 2, 4, 2, 1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [3, 0, 6, 0, 7, 0, 6, 0, 3]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [3, 0, 6, 0, 7, 0, 6, 0, 3]}
            }
        }
    ]
}
