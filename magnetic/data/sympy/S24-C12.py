# S24-C12 (S_24(C_12)): data/json/S24-C12.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['A', 'B', '1E1', '1E2', '1E3', '1E4', '1E5'],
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
                        'pointer': 'rotation/C12#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': 'B',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C12#/clebsch_gordan/products/1/couplings/0',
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
                        'pointer': 'rotation/C12#/clebsch_gordan/products/2/couplings/0',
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
                        'pointer': 'rotation/C12#/clebsch_gordan/products/4/couplings/0',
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
                        'pointer': 'rotation/C12#/clebsch_gordan/products/6/couplings/0',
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
                        'pointer': 'rotation/C12#/clebsch_gordan/products/8/couplings/0',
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
                        'pointer': 'rotation/C12#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': 'B',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A',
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
                        'c': 'A',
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
                        'c': 'A',
                        'kappa': 3,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric, row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A',
                        'kappa': 4,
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
                'a': 'B',
                'b': '1E1',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E5',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E5',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E2',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E4',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E4',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E3',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E4',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E2',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E5',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E1',
                'couplings': [
                    {
                        'N': (Rational(4,1) + Rational(4,1)*exp(2*pi*I*Rational(1,12)) + Rational(-2,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {
                                        'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': (Rational(4,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'A',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {
                                        'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C12#/clebsch_gordan/products/23/couplings/0',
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
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 2
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C12#/clebsch_gordan/products/25/couplings/0',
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
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 2
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C12#/clebsch_gordan/products/27/couplings/0',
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
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 2
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C12#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E5',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C12#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E4',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 2
                                    }
                                ]
                            }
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
                        'N': Rational(6,1),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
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
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C12#/clebsch_gordan/products/42/couplings/0',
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
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C12#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E4',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C12#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2}]
                            }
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
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E5',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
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
                'a': '1E3',
                'b': '1E3',
                'couplings': [
                    {
                        'N': Rational(4,1),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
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
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C12#/clebsch_gordan/products/57/couplings/0',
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
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E5',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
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
                'a': '1E3',
                'b': '1E5',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2',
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
                        'c': '1E4',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}]
                            }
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
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': Rational(6,1),
                        'c': 'A',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E4',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}]
                            }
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
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2}
                                ]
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
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}]
                            }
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
                        'N': (Rational(4,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': (Rational(4,1) + Rational(4,1)*exp(2*pi*I*Rational(1,12)) + Rational(-2,1)*exp(2*pi*I*Rational(3,12))),
                        'c': 'A',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}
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
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(2,1)
            ],
            [
                Rational(2,1),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(1,1),
                Rational(0,1),
                Rational(-1,1),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(-2,1)
            ],
            [
                Rational(2,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-2,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(2,1)
            ],
            [
                Rational(2,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(2,1),
                Rational(0,1),
                Rational(-2,1)
            ],
            [
                Rational(2,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(2,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(2,1)
            ],
            [
                Rational(2,1),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(1,1),
                Rational(0,1),
                Rational(-1,1),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(-2,1)
            ]
        ],
        'classes': [
            ['E'],
            ['C12', 'C1211'],
            ['C6', 'C65'],
            ['C4', 'C43'],
            ['C3', 'C32'],
            ['C125', 'C127'],
            ['C2']
        ],
        'rows': [
            ['A'],
            ['B', 'B'],
            ['1E1', '2E1'],
            ['1E2', '2E2'],
            ['1E3', '2E3'],
            ['1E4', '2E4'],
            ['1E5', '2E5']
        ]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'b',
            'indicator': -1,
            'irrep': 'B'
        },
        {'case': 'c', 'indicator': 0, 'irrep': '1E1', 'partner': '2E1'},
        {'case': 'c', 'indicator': 0, 'irrep': '1E2', 'partner': '2E2'},
        {'case': 'c', 'indicator': 0, 'irrep': '1E3', 'partner': '2E3'},
        {'case': 'c', 'indicator': 0, 'irrep': '1E4', 'partner': '2E4'},
        {'case': 'c', 'indicator': 0, 'irrep': '1E5', 'partner': '2E5'}
    ],
    'frame': {
        'matrix': [
            [Rational(1,1), Rational(0,1), Rational(0,1)],
            [Rational(0,1), Rational(1,1), Rational(0,1)],
            [Rational(0,1), Rational(0,1), Rational(1,1)]
        ],
        'node': 'n06'
    },
    'fusion': {
        'corepresentations': ['A', 'B', '1E1', '1E2', '1E3', '1E4', '1E5'],
        'products': [
            {'a': 'A', 'b': 'A', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {'a': 'A', 'b': 'B', 'terms': [{'corepresentation': 'B', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E1', 'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E2', 'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E3', 'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E4', 'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E5', 'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]},
            {'a': 'B', 'b': 'B', 'terms': [{'corepresentation': 'A', 'multiplicity': 4}]},
            {'a': 'B', 'b': '1E1', 'terms': [{'corepresentation': '1E5', 'multiplicity': 2}]},
            {'a': 'B', 'b': '1E2', 'terms': [{'corepresentation': '1E4', 'multiplicity': 2}]},
            {'a': 'B', 'b': '1E3', 'terms': [{'corepresentation': '1E3', 'multiplicity': 2}]},
            {'a': 'B', 'b': '1E4', 'terms': [{'corepresentation': '1E2', 'multiplicity': 2}]},
            {'a': 'B', 'b': '1E5', 'terms': [{'corepresentation': '1E1', 'multiplicity': 2}]},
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
                    {'corepresentation': 'B', 'multiplicity': 1},
                    {'corepresentation': '1E4', 'multiplicity': 1}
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
                    {'corepresentation': 'B', 'multiplicity': 1},
                    {'corepresentation': '1E2', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2',
                'b': '1E5',
                'terms': [
                    {'corepresentation': '1E3', 'multiplicity': 1},
                    {'corepresentation': '1E5', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3',
                'b': '1E3',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': 'B', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3',
                'b': '1E4',
                'terms': [
                    {'corepresentation': '1E1', 'multiplicity': 1},
                    {'corepresentation': '1E5', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3',
                'b': '1E5',
                'terms': [
                    {'corepresentation': '1E2', 'multiplicity': 1},
                    {'corepresentation': '1E4', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4',
                'b': '1E4',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E4', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E4',
                'b': '1E5',
                'terms': [
                    {'corepresentation': '1E1', 'multiplicity': 1},
                    {'corepresentation': '1E3', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E5',
                'b': '1E5',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E2', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/S24#',
        'H': 'rotation/C12#',
        'abstract_type': 'rotation/S24#/group/abstract_type',
        'allowed_properties': [
            {
                'irrep': 'B',
                'jahn': 'aV',
                'properties': ['the toroidal moment'],
                'spaces': ['polar-1']
            },
            {
                'irrep': 'B',
                'jahn': 'aeV2',
                'properties': ['the linear magnetoelectric effect'],
                'spaces': ['polar-1', 'axial-2']
            },
            {
                'irrep': 'B',
                'jahn': 'aV[V2]',
                'properties': ['the piezotoroidic effect', 'the imaginary part of second-harmonic generation'],
                'spaces': ['piezoelectric']
            },
            {
                'irrep': 'B',
                'jahn': 'a[V2]V',
                'properties': ['spontaneous gyrotropic birefringence'],
                'spaces': ['piezoelectric']
            },
            {
                'irrep': 'B',
                'jahn': 'aV3',
                'properties': ['the imaginary part of the second-order susceptibility'],
                'spaces': ['polar-1', 'axial-2', 'piezoelectric']
            },
            {
                'irrep': 'B',
                'jahn': 'aV{V2}',
                'properties': ['the imaginary part of optical rectification'],
                'spaces': ['polar-1', 'axial-2']
            }
        ],
        'antiunitary_character': 'B',
        'centralizer': {'normalizer_index': 2, 'symbol': "C_infh1'"},
        'gap_smallgroup_id': 'rotation/S24#/group/gap_smallgroup_id',
        'hermann_mauguin': "-24'",
        'images': {
            'axial_even': {'record': {'reason': 'outside-the-catalogue', 'value': None}, 'symbol': 'C_24'},
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/S24#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/S24#'
            },
            'polar_odd': {'record': {'reason': 'outside-the-catalogue', 'value': None}, 'symbol': 'C_24'}
        },
        'magnetic_type': 'III',
        'node': 'n06',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "D_infh1'"},
        'preimage': 'magnetic-double/2S24-C12#',
        'symbol': 'S_24(C_12)',
        'symmetry_number': 'rotation/S24#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/S24#/subduction_basis',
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
                'case': 'b',
                'complete': True,
                'corepresentation': 'B',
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
                    },
                    {
                        'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'exponents': '1,1'}],
                        'degree': 2
                    }
                ],
                'hilbert_series': {'denominator': [2, 2], 'numerator': [1, 0, 1]}
            },
            {
                'case': 'c',
                'complete': True,
                'corepresentation': '1E1',
                'dim': 2,
                'generators': [
                    {
                        'components': [
                            {
                                'e': (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                                'exponents': '1,1'
                            }
                        ],
                        'degree': 2
                    },
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '12,0'},
                            {'e': Rational(1,1), 'exponents': '0,12'}
                        ],
                        'degree': 12
                    },
                    {
                        'components': [{'exponents': '12,0', 'q': [1, 1]}, {'exponents': '0,12', 'q': [-1, 1]}],
                        'degree': 12,
                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                    }
                ],
                'hilbert_series': {'denominator': [2, 12], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
            },
            {
                'case': 'c',
                'complete': True,
                'corepresentation': '1E2',
                'dim': 2,
                'generators': [
                    {
                        'components': [
                            {
                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                'exponents': '1,1'
                            }
                        ],
                        'degree': 2
                    },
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
                'case': 'c',
                'complete': True,
                'corepresentation': '1E3',
                'dim': 2,
                'generators': [
                    {
                        'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'exponents': '1,1'}],
                        'degree': 2
                    },
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '4,0'},
                            {'e': Rational(1,1), 'exponents': '0,4'}
                        ],
                        'degree': 4
                    },
                    {
                        'components': [{'exponents': '4,0', 'q': [1, 1]}, {'exponents': '0,4', 'q': [-1, 1]}],
                        'degree': 4,
                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                    }
                ],
                'hilbert_series': {'denominator': [2, 4], 'numerator': [1, 0, 0, 0, 1]}
            },
            {
                'case': 'c',
                'complete': True,
                'corepresentation': '1E4',
                'dim': 2,
                'generators': [
                    {
                        'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'exponents': '1,1'}],
                        'degree': 2
                    },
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
                'case': 'c',
                'complete': True,
                'corepresentation': '1E5',
                'dim': 2,
                'generators': [
                    {
                        'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,24))), 'exponents': '1,1'}],
                        'degree': 2
                    },
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '12,0'},
                            {'e': Rational(1,1), 'exponents': '0,12'}
                        ],
                        'degree': 12
                    },
                    {
                        'components': [{'exponents': '12,0', 'q': [1, 1]}, {'exponents': '0,12', 'q': [-1, 1]}],
                        'degree': 12,
                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                    }
                ],
                'hilbert_series': {'denominator': [2, 12], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/g/table/0/A'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/u/table/1/A'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/g/table/2/A'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/u/table/3/A'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/g/table/4/A'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/u/table/0/A'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/g/table/1/A'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/u/table/2/A'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/g/table/3/A'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/u/table/4/A'
            },
            {
                'J': 0,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/g/table/0/B'
            },
            {
                'J': 1,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/u/table/1/B'
            },
            {
                'J': 2,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/g/table/2/B'
            },
            {
                'J': 3,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/u/table/3/B'
            },
            {
                'J': 4,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/g/table/4/B'
            },
            {
                'J': 0,
                'kind': 'magnetic',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/u/table/0/B'
            },
            {
                'J': 1,
                'kind': 'magnetic',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/g/table/1/B'
            },
            {
                'J': 2,
                'kind': 'magnetic',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/u/table/2/B'
            },
            {
                'J': 3,
                'kind': 'magnetic',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/g/table/3/B'
            },
            {
                'J': 4,
                'kind': 'magnetic',
                'multiplicity': 'rotation/S24#/subduction_o3/parities/u/table/4/B'
            }
        ],
        'rings': {
            'axial_even': {'reason': 'outside-the-catalogue', 'value': None},
            'axial_odd': 'rotation/S24#/invariants',
            'polar_even': 'rotation/S24#/invariants',
            'polar_odd': {'reason': 'outside-the-catalogue', 'value': None}
        },
        'two_vectors': {
            'counts': 'rotation/S24#/invariants/vector_pairs/0/counts',
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': 'rotation/S24#/invariants/vector_pairs/0/polynomials'
        },
        'vector_pairs': [
            {
                'counts': 'rotation/S24#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/S24#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/S24#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': 'rotation/S24#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/S24#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/S24#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/S24#/invariants/vector_pairs/2/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/S24#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': 'rotation/S24#/invariants/vector_pairs/2/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/S24#/invariants/vector_pairs/2/polynomials'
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
                'kinds': ['polar_odd', 'axial_odd'],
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
                    'rotation/S24#/invariants/vector_pairs/1/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/S24#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/S24#/invariants/vector_pairs/2/polynomials'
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
                    'rotation/S24#/invariants/vector_pairs/2/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/S24#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/S24#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/S24-C12.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A',
                'operators': {'terms': [{'irrep': 'A', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [1, 0, 1, 0, 1]},
                    'magnetic-toroidal': {'count': [0, 1, 0, 1, 0]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 24],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'b',
                'dimension': 2,
                'kramers': True,
                'level': 'B',
                'operators': {
                    'terms': [{'irrep': 'A', 'multiplicity': 1}, {'irrep': 'B', 'multiplicity': 3}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 1,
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
                    'electric-toroidal': {'count': [3, 1, 3, 1, 3]},
                    'magnetic': {'count': [1, 3, 1, 3, 1]},
                    'magnetic-toroidal': {'count': [3, 1, 3, 1, 3]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 24],
                        'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 6, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 6, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1]
                    }
                }
            },
            {
                'blocks': ['1E1', '2E1'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1E1',
                'operators': {
                    'terms': [
                        {'irrep': 'A', 'multiplicity': 1},
                        {'irrep': 'B', 'multiplicity': 1},
                        {'irrep': '1E2', 'multiplicity': 1}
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
                        'electric-toroidal': [0, 2],
                        'magnetic': [1, 2],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 3, 1, 3]},
                    'electric-toroidal': {'count': [1, 1, 1, 3, 1]},
                    'magnetic': {'count': [1, 1, 3, 1, 3]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 3, 1]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 24],
                        'numerator': [1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [1, 1, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [1, 1, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                    }
                }
            },
            {
                'blocks': ['1E2', '2E2'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': '1E2',
                'operators': {
                    'terms': [
                        {'irrep': 'A', 'multiplicity': 1},
                        {'irrep': 'B', 'multiplicity': 1},
                        {'irrep': '1E4', 'multiplicity': 1}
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
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [1, 1, 1, 1, 3]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 24],
                        'numerator': [1, 1, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 2, 2, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 1, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [1, 1, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 2, 2, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [1, 1, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 2, 2, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [1, 1, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 2, 2, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 1, 1]
                    }
                }
            },
            {
                'blocks': ['1E3', '2E3'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1E3',
                'operators': {
                    'terms': [
                        {'irrep': 'A', 'multiplicity': 1},
                        {'irrep': 'B', 'multiplicity': 1},
                        {'irrep': '1E6', 'multiplicity': 1}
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
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'blocks': ['1E4', '2E4'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1E4',
                'operators': {
                    'terms': [
                        {'irrep': 'A', 'multiplicity': 1},
                        {'irrep': 'B', 'multiplicity': 1},
                        {'irrep': '1E8', 'multiplicity': 1}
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
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 3]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 3]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 24],
                        'numerator': [1, 1, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 2, 2, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 1, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [1, 1, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 2, 2, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [1, 1, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 2, 2, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [1, 1, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 2, 2, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 1, 1]
                    }
                }
            },
            {
                'blocks': ['1E5', '2E5'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1E5',
                'operators': {
                    'terms': [
                        {'irrep': 'A', 'multiplicity': 1},
                        {'irrep': 'B', 'multiplicity': 1},
                        {'irrep': '1E10', 'multiplicity': 1}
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
                    'electric-toroidal': {'count': [1, 1, 3, 1, 3]},
                    'magnetic': {'count': [1, 1, 1, 3, 1]},
                    'magnetic-toroidal': {'count': [1, 1, 3, 1, 3]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 24],
                        'numerator': [1, 1, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [1, 1, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1, 1]
                    }
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'A', 'multiplicity': 2},
                        {'irrep': 'B', 'multiplicity': 1},
                        {'irrep': '1E1', 'multiplicity': 1},
                        {'irrep': '1E2', 'multiplicity': 1},
                        {'irrep': '1E11', 'multiplicity': 1}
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
                    'electric': {'count': [2, 3, 6, 3, 6]},
                    'electric-toroidal': {'count': [1, 4, 3, 6, 3]},
                    'magnetic': {'count': [2, 3, 6, 3, 6]},
                    'magnetic-toroidal': {'count': [1, 4, 3, 6, 3]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 24],
                        'numerator': [2, 3, 4, 0, 0, 0, 0, 0, 0, 0, 0, 4, 4, 6, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 4, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [1, 4, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 6, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0, 4, 3, 2]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [2, 3, 4, 0, 0, 0, 0, 0, 0, 0, 0, 4, 4, 6, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 4, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [1, 4, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 6, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0, 4, 3, 2]
                    }
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A', 'multiplicity': 3},
                        {'irrep': 'B', 'multiplicity': 2},
                        {'irrep': '1E1', 'multiplicity': 2},
                        {'irrep': '1E2', 'multiplicity': 2},
                        {'irrep': '1E3', 'multiplicity': 1},
                        {'irrep': '1E4', 'multiplicity': 1},
                        {'irrep': '1E9', 'multiplicity': 1},
                        {'irrep': '1E10', 'multiplicity': 1},
                        {'irrep': '1E11', 'multiplicity': 2}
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
                    'electric': {'count': [3, 6, 11, 10, 15]},
                    'electric-toroidal': {'count': [2, 7, 8, 13, 10]},
                    'magnetic': {'count': [3, 6, 11, 10, 15]},
                    'magnetic-toroidal': {'count': [2, 7, 8, 13, 10]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 24],
                        'numerator': [3, 6, 8, 4, 4, 0, 0, 0, 0, 4, 4, 8, 8, 10, 6, 6, 2, 2, 0, 0, 2, 2, 6, 6, 7, 2]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [2, 7, 6, 6, 2, 2, 0, 0, 2, 2, 6, 6, 10, 8, 8, 4, 4, 0, 0, 0, 0, 4, 4, 8, 6, 3]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [3, 6, 8, 4, 4, 0, 0, 0, 0, 4, 4, 8, 8, 10, 6, 6, 2, 2, 0, 0, 2, 2, 6, 6, 7, 2]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [2, 7, 6, 6, 2, 2, 0, 0, 2, 2, 6, 6, 10, 8, 8, 4, 4, 0, 0, 0, 0, 4, 4, 8, 6, 3]
                    }
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': 'B',
            'terms': [{'irrep': 'A', 'multiplicity': 1}, {'irrep': 'B', 'multiplicity': 3}]
        },
        {
            'corepresentation': '1E1',
            'terms': [
                {'irrep': 'A', 'multiplicity': 1},
                {'irrep': 'B', 'multiplicity': 1},
                {'irrep': '1E2', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': '1E2',
            'terms': [
                {'irrep': 'A', 'multiplicity': 1},
                {'irrep': 'B', 'multiplicity': 1},
                {'irrep': '1E4', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': '1E3',
            'terms': [
                {'irrep': 'A', 'multiplicity': 1},
                {'irrep': 'B', 'multiplicity': 1},
                {'irrep': '1E6', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': '1E4',
            'terms': [
                {'irrep': 'A', 'multiplicity': 1},
                {'irrep': 'B', 'multiplicity': 1},
                {'irrep': '1E8', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': '1E5',
            'terms': [
                {'irrep': 'A', 'multiplicity': 1},
                {'irrep': 'B', 'multiplicity': 1},
                {'irrep': '1E10', 'multiplicity': 1}
            ]
        }
    ],
    'orbifold': {
        'G': 'rotation/S24#/orbifold',
        'H': 'rotation/C12#/orbifold',
        'images': {
            'axial_even': {'reason': 'outside-the-catalogue', 'value': None},
            'axial_odd': 'rotation/S24#/orbifold',
            'polar_even': 'rotation/S24#/orbifold',
            'polar_odd': {'reason': 'outside-the-catalogue', 'value': None}
        }
    },
    'permutation_representations': 'rotation/S24#/permutation_representations',
    'representative': 12,
    'schema': 'point-group-atlas/magnetic/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'C12', 'elements': [1], 'sign': 1},
        {'class': 'C6', 'elements': [2], 'sign': 1},
        {'class': 'C4', 'elements': [3], 'sign': 1},
        {'class': 'C3', 'elements': [4], 'sign': 1},
        {'class': 'C125', 'elements': [5], 'sign': 1},
        {'class': 'C2', 'elements': [6], 'sign': 1},
        {'class': 'C127', 'elements': [7], 'sign': 1},
        {'class': 'C32', 'elements': [8], 'sign': 1},
        {'class': 'C43', 'elements': [9], 'sign': 1},
        {'class': 'C65', 'elements': [10], 'sign': 1},
        {'class': 'C1211', 'elements': [11], 'sign': 1},
        {'class': 'S24', 'elements': [12], 'sign': -1},
        {'class': 'S8', 'elements': [13], 'sign': -1},
        {'class': 'S245', 'elements': [14], 'sign': -1},
        {'class': 'S247', 'elements': [15], 'sign': -1},
        {'class': 'S83', 'elements': [16], 'sign': -1},
        {'class': 'S2411', 'elements': [17], 'sign': -1},
        {'class': 'S2413', 'elements': [18], 'sign': -1},
        {'class': 'S85', 'elements': [19], 'sign': -1},
        {'class': 'S2417', 'elements': [20], 'sign': -1},
        {'class': 'S2419', 'elements': [21], 'sign': -1},
        {'class': 'S87', 'elements': [22], 'sign': -1},
        {'class': 'S2423', 'elements': [23], 'sign': -1}
    ],
    'splitting': [
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'A',
            'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'B',
            'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,24))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E1',
            'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E2',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E2',
            'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E3',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E3',
            'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E4',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {
                            'mu': 2,
                            'terms': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2}]
                        }
                    ]
                }
            ],
            'irrep': '1E4',
            'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E5',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,24))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E5',
            'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'B',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E6',
            'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E5',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,24))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': '1E7',
            'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E4',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {
                            'mu': 2,
                            'terms': [{'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1}]
                        }
                    ]
                }
            ],
            'irrep': '1E8',
            'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E3',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': '1E9',
            'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E2',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': '1E10',
            'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,24))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': '1E11',
            'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'J_max': 10,
            'J_min': 0,
            'block_count': 66,
            'blocks': [
                {
                    'J': 0,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'B', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 1,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,24))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E11', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,24))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': '1E2',
                    'dim': 2,
                    'from': {'irrep': '1E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'B', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,24))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': '1E2',
                    'dim': 2,
                    'from': {'irrep': '1E10', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': '1E3',
                    'dim': 2,
                    'from': {'irrep': '1E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E11', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,24))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '1E2',
                    'dim': 2,
                    'from': {'irrep': '1E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '1E3',
                    'dim': 2,
                    'from': {'irrep': '1E9', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'm': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '1E4',
                    'dim': 2,
                    'from': {'irrep': '1E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'B', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,24))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '1E2',
                    'dim': 2,
                    'from': {'irrep': '1E10', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '1E3',
                    'dim': 2,
                    'from': {'irrep': '1E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '1E4',
                    'dim': 2,
                    'from': {'irrep': '1E8', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'm': -4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '1E5',
                    'dim': 2,
                    'from': {'irrep': '1E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,24))), 'm': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'corepresentation': 'B',
                    'dim': 2,
                    'from': {'irrep': '1E6', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -6}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E11', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,24))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '1E2',
                    'dim': 2,
                    'from': {'irrep': '1E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '1E3',
                    'dim': 2,
                    'from': {'irrep': '1E9', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'm': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '1E4',
                    'dim': 2,
                    'from': {'irrep': '1E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '1E5',
                    'dim': 2,
                    'from': {'irrep': '1E7', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,24))), 'm': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'B', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'B',
                    'dim': 2,
                    'from': {'irrep': '1E6', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,24))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E2',
                    'dim': 2,
                    'from': {'irrep': '1E10', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E3',
                    'dim': 2,
                    'from': {'irrep': '1E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E4',
                    'dim': 2,
                    'from': {'irrep': '1E8', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'm': -4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E5',
                    'dim': 2,
                    'from': {'irrep': '1E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,24))), 'm': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E5',
                    'dim': 2,
                    'from': {'irrep': '1E7', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,24))), 'm': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': 'B',
                    'dim': 2,
                    'from': {'irrep': '1E6', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -6}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E11', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,24))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E2',
                    'dim': 2,
                    'from': {'irrep': '1E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E3',
                    'dim': 2,
                    'from': {'irrep': '1E9', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'm': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E4',
                    'dim': 2,
                    'from': {'irrep': '1E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E4',
                    'dim': 2,
                    'from': {'irrep': '1E8', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -8}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'm': 8}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E5',
                    'dim': 2,
                    'from': {'irrep': '1E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,24))), 'm': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E5',
                    'dim': 2,
                    'from': {'irrep': '1E7', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,24))), 'm': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'B', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'B',
                    'dim': 2,
                    'from': {'irrep': '1E6', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,24))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E2',
                    'dim': 2,
                    'from': {'irrep': '1E10', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E3',
                    'dim': 2,
                    'from': {'irrep': '1E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E3',
                    'dim': 2,
                    'from': {'irrep': '1E9', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'm': 9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E4',
                    'dim': 2,
                    'from': {'irrep': '1E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -8}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 8}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E4',
                    'dim': 2,
                    'from': {'irrep': '1E8', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'm': -4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E5',
                    'dim': 2,
                    'from': {'irrep': '1E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,24))), 'm': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E5',
                    'dim': 2,
                    'from': {'irrep': '1E7', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,24))), 'm': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': 'B',
                    'dim': 2,
                    'from': {'irrep': '1E6', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -6}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E11', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,24))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E2',
                    'dim': 2,
                    'from': {'irrep': '1E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E2',
                    'dim': 2,
                    'from': {'irrep': '1E10', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -10}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'm': 10}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E3',
                    'dim': 2,
                    'from': {'irrep': '1E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': 9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E3',
                    'dim': 2,
                    'from': {'irrep': '1E9', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'm': -3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E4',
                    'dim': 2,
                    'from': {'irrep': '1E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E4',
                    'dim': 2,
                    'from': {'irrep': '1E8', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -8}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'm': 8}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E5',
                    'dim': 2,
                    'from': {'irrep': '1E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(5,24))), 'm': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E5',
                    'dim': 2,
                    'from': {'irrep': '1E7', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(5,24))), 'm': -5}],
                            'mu': 2
                        }
                    ]
                }
            ],
            'vector_count': 121
        },
        'from': 'rotation/S24#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {'1E1': 0, '1E2': 0, '1E3': 0, '1E4': 0, '1E5': 0, 'A': 1, 'B': 0},
            {'1E1': 1, '1E2': 0, '1E3': 0, '1E4': 0, '1E5': 0, 'A': 1, 'B': 0},
            {'1E1': 1, '1E2': 1, '1E3': 0, '1E4': 0, '1E5': 0, 'A': 1, 'B': 0},
            {'1E1': 1, '1E2': 1, '1E3': 1, '1E4': 0, '1E5': 0, 'A': 1, 'B': 0},
            {'1E1': 1, '1E2': 1, '1E3': 1, '1E4': 1, '1E5': 0, 'A': 1, 'B': 0},
            {'1E1': 1, '1E2': 1, '1E3': 1, '1E4': 1, '1E5': 1, 'A': 1, 'B': 0},
            {'1E1': 1, '1E2': 1, '1E3': 1, '1E4': 1, '1E5': 1, 'A': 1, 'B': 1}
        ],
        'u': [
            {'1E1': 0, '1E2': 0, '1E3': 0, '1E4': 0, '1E5': 0, 'A': 1, 'B': 0},
            {'1E1': 1, '1E2': 0, '1E3': 0, '1E4': 0, '1E5': 0, 'A': 1, 'B': 0},
            {'1E1': 1, '1E2': 1, '1E3': 0, '1E4': 0, '1E5': 0, 'A': 1, 'B': 0},
            {'1E1': 1, '1E2': 1, '1E3': 1, '1E4': 0, '1E5': 0, 'A': 1, 'B': 0},
            {'1E1': 1, '1E2': 1, '1E3': 1, '1E4': 1, '1E5': 0, 'A': 1, 'B': 0},
            {'1E1': 1, '1E2': 1, '1E3': 1, '1E4': 1, '1E5': 1, 'A': 1, 'B': 0},
            {'1E1': 1, '1E2': 1, '1E3': 1, '1E4': 1, '1E5': 1, 'A': 1, 'B': 1}
        ]
    },
    'subduction_o3': 'rotation/C12#/subduction_o3',
    'subgroup_lattice': {
        'lattice': 'rotation/S24#/subgroup_lattice',
        'nodes': [
            {'magnetic_type': 'I', 'node': 'n00', 'record': 'rotation/C1#', 'symbol': 'C_1'},
            {'magnetic_type': 'I', 'node': 'n01', 'record': 'rotation/C2#', 'symbol': 'C_2'},
            {'magnetic_type': 'I', 'node': 'n02', 'record': 'rotation/C3#', 'symbol': 'C_3'},
            {'magnetic_type': 'I', 'node': 'n03', 'record': 'rotation/C4#', 'symbol': 'C_4'},
            {'magnetic_type': 'I', 'node': 'n04', 'record': 'rotation/C6#', 'symbol': 'C_6'},
            {
                'magnetic_type': 'III',
                'node': 'n05',
                'record': 'magnetic/S8-C4#',
                'symbol': 'S_8(C_4)',
                'unitary': {'member': 0, 'node': 'n03'}
            },
            {'magnetic_type': 'I', 'node': 'n06', 'record': 'rotation/C12#', 'symbol': 'C_12'},
            {
                'magnetic_type': 'III',
                'node': 'n07',
                'record': 'magnetic/S24-C12#',
                'symbol': 'S_24(C_12)',
                'unitary': {'member': 0, 'node': 'n06'}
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
            'corepresentation': 'B',
            'symmetrized_cube': [{'corepresentation': 'B', 'multiplicity': 2}],
            'symmetrized_square': [{'corepresentation': 'A', 'multiplicity': 3}]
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
                {'corepresentation': 'B', 'multiplicity': 1},
                {'corepresentation': '1E2', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E4', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1E3',
            'symmetrized_cube': [{'corepresentation': '1E3', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': 'B', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1E4',
            'symmetrized_cube': [
                {'corepresentation': 'A', 'multiplicity': 2},
                {'corepresentation': '1E4', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E4', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1E5',
            'symmetrized_cube': [
                {'corepresentation': '1E3', 'multiplicity': 1},
                {'corepresentation': '1E5', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E2', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/C12#/character_table/irreps',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [1, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'counts': {'1,1': 9, '1,2': 4, '1,3': 18, '2,1': 12, '2,2': 8, '3,1': 18},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 9, '1,2': 12, '1,3': 18, '2,1': 4, '2,2': 8, '3,1': 18},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'B',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3]
                },
                'polar_odd': {
                    'denominator': [1, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 5, '1,2': 4, '1,3': 14, '2,1': 4, '2,2': 18, '3,1': 14},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 4, '1,3': 14, '2,1': 4, '2,2': 18, '3,1': 14},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 8, '1,3': 6, '2,1': 4, '2,2': 18, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 8, '2,2': 18, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 24],
                    'numerator': [1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1, 1]
                },
                'polar_odd': {
                    'denominator': [1, 2, 24],
                    'numerator': [1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 10, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 10, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E2',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 24],
                    'numerator': [1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 2, 2, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 1, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 2, 2, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 1, 1]
                },
                'polar_odd': {
                    'denominator': [1, 2, 24],
                    'numerator': [1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]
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
                'axial_even': {'denominator': [1, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [1, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [1, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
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
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 8, '3,1': 8},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 8, '3,1': 8},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E4',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 2, 2, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 1, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 2, 2, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 1, 1]
                },
                'polar_odd': {
                    'denominator': [1, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 8, '1,3': 6, '2,1': 8, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 8, '1,3': 6, '2,1': 8, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 4, '1,3': 14, '2,1': 8, '2,2': 8, '3,1': 14},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 8, '1,3': 14, '2,1': 4, '2,2': 8, '3,1': 14},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E5',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1]
                },
                'polar_odd': {
                    'denominator': [1, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 12, '1,2': 12, '1,3': 30, '2,1': 12, '2,2': 38, '3,1': 30},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 12, '1,3': 30, '2,1': 12, '2,2': 38, '3,1': 30},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 20, '1,3': 16, '2,1': 12, '2,2': 38, '3,1': 16},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 12, '1,3': 16, '2,1': 20, '2,2': 38, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 24],
                    'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [2, 3, 4, 0, 0, 0, 0, 0, 0, 0, 0, 4, 4, 6, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 4, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [2, 3, 4, 0, 0, 0, 0, 0, 0, 0, 0, 4, 4, 6, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 4, 1]
                },
                'polar_odd': {
                    'denominator': [1, 2, 24],
                    'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 21, '1,2': 30, '1,3': 60, '2,1': 30, '2,2': 74, '3,1': 60},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 21, '1,2': 30, '1,3': 60, '2,1': 30, '2,2': 74, '3,1': 60},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 16, '1,2': 38, '1,3': 44, '2,1': 30, '2,2': 74, '3,1': 44},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 16, '1,2': 30, '1,3': 44, '2,1': 38, '2,2': 74, '3,1': 44},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {
                    'denominator': [1, 2, 24],
                    'numerator': [3, 4, 4, 2, 2, 0, 0, 0, 0, 2, 2, 4, 4, 4, 2, 2, 0, 0, 0, 0, 2, 2, 4, 4, 3]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [3, 6, 8, 4, 4, 0, 0, 0, 0, 4, 4, 8, 8, 10, 6, 6, 2, 2, 0, 0, 2, 2, 6, 6, 7, 2]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [3, 6, 8, 4, 4, 0, 0, 0, 0, 4, 4, 8, 8, 10, 6, 6, 2, 2, 0, 0, 2, 2, 6, 6, 7, 2]
                },
                'polar_odd': {
                    'denominator': [1, 2, 24],
                    'numerator': [3, 4, 4, 2, 2, 0, 0, 0, 0, 2, 2, 4, 4, 4, 2, 2, 0, 0, 0, 0, 2, 2, 4, 4, 3]
                }
            }
        }
    ]
}
