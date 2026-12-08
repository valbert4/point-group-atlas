# D10d-D10 (D_10d(D_10)): data/json/D10d-D10.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['A1', 'A2', 'B1', 'E1', 'E2', 'E3', 'E4'],
        'kind': 'table',
        'products': [
            {
                'a': 'A1',
                'b': 'A1',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'A2',
                'couplings': [
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'B1',
                'couplings': [
                    {
                        'c': 'B1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E1',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E2',
                'couplings': [
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E3',
                'couplings': [
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E4',
                'couplings': [
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'A2',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'B1',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'B1',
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
                'a': 'A2',
                'b': 'E1',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E2',
                'couplings': [
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E3',
                'couplings': [
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E4',
                'couplings': [
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'B1',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1',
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
                        'c': 'A1',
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
                        'c': 'A2',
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
                        'c': 'A2',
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
                'a': 'B1',
                'b': 'E1',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E4',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'E4',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(7,20))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,20))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E2',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E3',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 1}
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                                        'i': 2,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                        'i': 2,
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
                'a': 'B1',
                'b': 'E3',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 2},
                                    {
                                        'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 2,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {
                                        'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 2,
                                        'k': 1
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E4',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 1}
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
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E1',
                'couplings': [
                    {
                        'N': (Rational(4,1) + Rational(-2,1)*exp(2*pi*I*Rational(2,5)) + Rational(-2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(4,1) + Rational(2,1)*exp(2*pi*I*Rational(2,5)) + Rational(2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10#/clebsch_gordan/products/26/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E2',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10#/clebsch_gordan/products/27/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E3',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10#/clebsch_gordan/products/28/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E4',
                'couplings': [
                    {
                        'c': 'B1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E3',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E2',
                'couplings': [
                    {
                        'N': (Rational(2,1) + Rational(-2,1)*exp(2*pi*I*Rational(2,5)) + Rational(-2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(6,1) + Rational(2,1)*exp(2*pi*I*Rational(2,5)) + Rational(2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10#/clebsch_gordan/products/30/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E3',
                'couplings': [
                    {
                        'c': 'B1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E4',
                'couplings': [
                    {
                        'N': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E4',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E3',
                'couplings': [
                    {
                        'N': (Rational(6,1) + Rational(2,1)*exp(2*pi*I*Rational(2,5)) + Rational(2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {
                                        'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(-2,1)*exp(2*pi*I*Rational(2,5)) + Rational(-2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E4',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(3,5))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E4',
                'couplings': [
                    {
                        'N': (Rational(3,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 2,
                                        'k': 1
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 1,
                                        'k': 2
                                    }
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(3,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E3',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4',
                'b': 'E4',
                'couplings': [
                    {
                        'N': (Rational(4,1) + Rational(2,1)*exp(2*pi*I*Rational(2,5)) + Rational(2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(4,1) + Rational(-2,1)*exp(2*pi*I*Rational(2,5)) + Rational(-2,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'A2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                        'c': 'E2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 2,
                                        'k': 2
                                    }
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                                        'i': 1,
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
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(-2,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(2,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(-2,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(2,1),
                Rational(0,1)
            ]
        ],
        'classes': [['E'], ['C10'], ['C5'], ['C103'], ['C52'], ['C2'], ['C2p', 'C2pp']],
        'rows': [['A1'], ['A2'], ['B1', 'B2'], ['E1'], ['E2'], ['E3'], ['E4']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A1'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A2'
        },
        {'case': 'c', 'indicator': 0, 'irrep': 'B1', 'partner': 'B2'},
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(2,5)))],
                    [Rational(1,1), Rational(0,1)]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E1'
        },
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [
                        Rational(0,1),
                        (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5)))
                    ],
                    [Rational(1,1), Rational(0,1)]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E2'
        },
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [Rational(0,1), (Rational(-1,1)*exp(2*pi*I*Rational(1,5)))],
                    [Rational(1,1), Rational(0,1)]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E3'
        },
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,5)))],
                    [Rational(1,1), Rational(0,1)]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E4'
        }
    ],
    'frame': {
        'matrix': [
            [Rational(1,1), Rational(0,1), Rational(0,1)],
            [Rational(0,1), Rational(1,1), Rational(0,1)],
            [Rational(0,1), Rational(0,1), Rational(1,1)]
        ],
        'node': 'n12'
    },
    'fusion': {
        'corepresentations': ['A1', 'A2', 'B1', 'E1', 'E2', 'E3', 'E4'],
        'products': [
            {'a': 'A1', 'b': 'A1', 'terms': [{'corepresentation': 'A1', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'A2', 'terms': [{'corepresentation': 'A2', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'B1', 'terms': [{'corepresentation': 'B1', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'E1', 'terms': [{'corepresentation': 'E1', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'E2', 'terms': [{'corepresentation': 'E2', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'E3', 'terms': [{'corepresentation': 'E3', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'E4', 'terms': [{'corepresentation': 'E4', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'A2', 'terms': [{'corepresentation': 'A1', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'B1', 'terms': [{'corepresentation': 'B1', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E1', 'terms': [{'corepresentation': 'E1', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E2', 'terms': [{'corepresentation': 'E2', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E3', 'terms': [{'corepresentation': 'E3', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E4', 'terms': [{'corepresentation': 'E4', 'multiplicity': 1}]},
            {
                'a': 'B1',
                'b': 'B1',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 2},
                    {'corepresentation': 'A2', 'multiplicity': 2}
                ]
            },
            {'a': 'B1', 'b': 'E1', 'terms': [{'corepresentation': 'E4', 'multiplicity': 2}]},
            {'a': 'B1', 'b': 'E2', 'terms': [{'corepresentation': 'E3', 'multiplicity': 2}]},
            {'a': 'B1', 'b': 'E3', 'terms': [{'corepresentation': 'E2', 'multiplicity': 2}]},
            {'a': 'B1', 'b': 'E4', 'terms': [{'corepresentation': 'E1', 'multiplicity': 2}]},
            {
                'a': 'E1',
                'b': 'E1',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E2', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E2',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E3',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E4', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E4',
                'terms': [
                    {'corepresentation': 'B1', 'multiplicity': 1},
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E2',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E4', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E3',
                'terms': [
                    {'corepresentation': 'B1', 'multiplicity': 1},
                    {'corepresentation': 'E1', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E4',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E4', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E3',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E4', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E4',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E4',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E2', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/D10d#',
        'H': 'rotation/D10#',
        'abstract_type': 'rotation/D10d#/group/abstract_type',
        'allowed_properties': [
            {
                'irrep': 'B1',
                'jahn': 'aeV2',
                'properties': ['the linear magnetoelectric effect'],
                'spaces': ['polar-1', 'axial-2']
            },
            {
                'irrep': 'B1',
                'jahn': 'aV[V2]',
                'properties': ['the piezotoroidic effect', 'the imaginary part of second-harmonic generation'],
                'spaces': ['piezoelectric']
            },
            {
                'irrep': 'B1',
                'jahn': 'a[V2]V',
                'properties': ['spontaneous gyrotropic birefringence'],
                'spaces': ['piezoelectric']
            },
            {
                'irrep': 'B1',
                'jahn': 'aV3',
                'properties': ['the imaginary part of the second-order susceptibility'],
                'spaces': ['polar-1', 'axial-2', 'piezoelectric']
            },
            {
                'irrep': 'B1',
                'jahn': 'aV{V2}',
                'properties': ['the imaginary part of optical rectification'],
                'spaces': ['polar-1', 'axial-2']
            }
        ],
        'antiunitary_character': 'B1',
        'centralizer': {'normalizer_index': 20, 'symbol': "C_2h1'"},
        'gap_smallgroup_id': 'rotation/D10d#/group/gap_smallgroup_id',
        'hermann_mauguin': "-20'2m'",
        'images': {
            'axial_even': {'record': {'reason': 'outside-the-catalogue', 'value': None}, 'symbol': 'D_20'},
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D10d#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D10d#'
            },
            'polar_odd': {'record': {'reason': 'outside-the-catalogue', 'value': None}, 'symbol': 'D_20'}
        },
        'magnetic_type': 'III',
        'node': 'n12',
        'normalizer': {'index': 4, 'symbol': "D_20h1'"},
        'preimage': 'magnetic-double/2D10d-D10#',
        'symbol': 'D_10d(D_10)',
        'symmetry_number': 'rotation/D10d#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/D10d#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A1',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '1'}], 'degree': 1}],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A2',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'c',
                'complete': True,
                'corepresentation': 'B1',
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
                'corepresentation': 'E1',
                'dim': 2,
                'generators': [
                    {
                        'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20))), 'exponents': '1,1'}],
                        'degree': 2
                    },
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '10,0'},
                            {'e': Rational(1,1), 'exponents': '0,10'}
                        ],
                        'degree': 10
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D10#/subduction_unitary/levels/0/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D10#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E2',
                'dim': 2,
                'generators': [
                    {
                        'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,5))), 'exponents': '1,1'}],
                        'degree': 2
                    },
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '5,0'},
                            {'e': Rational(1,1), 'exponents': '0,5'}
                        ],
                        'degree': 5
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D10#/subduction_unitary/levels/1/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D10#/subduction_unitary/levels/1/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E3',
                'dim': 2,
                'generators': [
                    {
                        'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'exponents': '1,1'}],
                        'degree': 2
                    },
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '10,0'},
                            {'e': Rational(1,1), 'exponents': '0,10'}
                        ],
                        'degree': 10
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D10#/subduction_unitary/levels/2/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D10#/subduction_unitary/levels/2/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E4',
                'dim': 2,
                'generators': [
                    {
                        'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'exponents': '1,1'}],
                        'degree': 2
                    },
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '5,0'},
                            {'e': Rational(1,1), 'exponents': '0,5'}
                        ],
                        'degree': 5
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D10#/subduction_unitary/levels/3/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D10#/subduction_unitary/levels/3/symmetric/generating_function/numerators/0/coefficients'
                }
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/g/table/0/A1'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/u/table/1/A1'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/g/table/2/A1'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/u/table/3/A1'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/g/table/4/A1'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/u/table/0/A1'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/g/table/1/A1'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/u/table/2/A1'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/g/table/3/A1'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/u/table/4/A1'
            },
            {
                'J': 0,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/g/table/0/B1'
            },
            {
                'J': 1,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/u/table/1/B1'
            },
            {
                'J': 2,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/g/table/2/B1'
            },
            {
                'J': 3,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/u/table/3/B1'
            },
            {
                'J': 4,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/g/table/4/B1'
            },
            {
                'J': 0,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/u/table/0/B1'
            },
            {
                'J': 1,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/g/table/1/B1'
            },
            {
                'J': 2,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/u/table/2/B1'
            },
            {
                'J': 3,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/g/table/3/B1'
            },
            {
                'J': 4,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D10d#/subduction_o3/parities/u/table/4/B1'
            }
        ],
        'rings': {
            'axial_even': {'reason': 'outside-the-catalogue', 'value': None},
            'axial_odd': 'rotation/D10d#/invariants',
            'polar_even': 'rotation/D10d#/invariants',
            'polar_odd': {'reason': 'outside-the-catalogue', 'value': None}
        },
        'two_vectors': {
            'counts': 'rotation/D10d#/invariants/vector_pairs/0/counts',
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': 'rotation/D10d#/invariants/vector_pairs/0/polynomials'
        },
        'vector_pairs': [
            {
                'counts': 'rotation/D10d#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/D10d#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/D10d#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': 'rotation/D10d#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/D10d#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/D10d#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/D10d#/invariants/vector_pairs/2/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/D10d#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': 'rotation/D10d#/invariants/vector_pairs/2/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/D10d#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 1},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 2},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 3},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [{'0,1,0;1,0,1': Rational(-1,1), '1,0,0;0,1,1': Rational(1,1)}]
                    },
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/D10d#/invariants/vector_pairs/1/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D10d#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/D10d#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 1},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 2},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 3},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['axial_even', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [{'0,1,0;1,0,1': Rational(-1,1), '1,0,0;0,1,1': Rational(1,1)}]
                    },
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/D10d#/invariants/vector_pairs/2/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D10d#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/D10d#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/D10d-D10.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A1',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 0, 1, 0, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A2',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 0, 1, 0, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'blocks': ['B1', 'B2'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': 'B1',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'B1', 'multiplicity': 1},
                        {'irrep': 'B2', 'multiplicity': 2}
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
                    'electric': {'count': [1, 2, 1, 2, 1]},
                    'electric-toroidal': {'count': [1, 0, 1, 0, 1]},
                    'magnetic': {'count': [1, 2, 1, 2, 1]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 20],
                        'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 20],
                        'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E1',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'B2', 'multiplicity': 1},
                        {'irrep': 'E2', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [1, 2], 'magnetic': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 2, 1, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [1, 1, 2, 1, 2]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 1, 0]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 20],
                        'numerator': [1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 0, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 20],
                        'numerator': [1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E2',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'B2', 'multiplicity': 1},
                        {'irrep': 'E4', 'multiplicity': 1}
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
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 2]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 20],
                        'numerator': [1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 20],
                        'numerator': [1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E3',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'B2', 'multiplicity': 1},
                        {'irrep': 'E6', 'multiplicity': 1}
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
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 1]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 20],
                        'numerator': [1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 20],
                        'numerator': [1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E4',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'B2', 'multiplicity': 1},
                        {'irrep': 'E8', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [2],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 2, 1]},
                    'electric-toroidal': {'count': [0, 0, 1, 0, 1]},
                    'magnetic': {'count': [1, 1, 1, 2, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 20],
                        'numerator': [1, 1, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 20],
                        'numerator': [1, 1, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1]
                    }
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 2},
                        {'irrep': 'B2', 'multiplicity': 1},
                        {'irrep': 'E1', 'multiplicity': 1},
                        {'irrep': 'E2', 'multiplicity': 1},
                        {'irrep': 'E9', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 2, 4, 2, 4]},
                    'electric-toroidal': {'count': [0, 1, 1, 2, 1]},
                    'magnetic': {'count': [2, 2, 4, 2, 4]},
                    'magnetic-toroidal': {'count': [0, 1, 1, 2, 1]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 20],
                        'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 3, 1, 1, 0, 0, 0, 0, 1, 1, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 1, 1, 1, 0, 0, 0, 0, 1, 1, 3, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 2]
                    },
                    'magnetic': {
                        'denominator': [2, 20],
                        'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 3, 1, 1, 0, 0, 0, 0, 1, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 1, 1, 1, 0, 0, 0, 0, 1, 1, 3, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 2]
                    }
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 3},
                        {'irrep': 'B2', 'multiplicity': 2},
                        {'irrep': 'E1', 'multiplicity': 2},
                        {'irrep': 'E2', 'multiplicity': 2},
                        {'irrep': 'E3', 'multiplicity': 1},
                        {'irrep': 'E4', 'multiplicity': 1},
                        {'irrep': 'E7', 'multiplicity': 1},
                        {'irrep': 'E8', 'multiplicity': 1},
                        {'irrep': 'E9', 'multiplicity': 2}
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
                    'electric': {'count': [3, 4, 7, 6, 9]},
                    'electric-toroidal': {'count': [0, 2, 3, 5, 4]},
                    'magnetic': {'count': [3, 4, 7, 6, 9]},
                    'magnetic-toroidal': {'count': [0, 2, 3, 5, 4]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 20],
                        'numerator': [3, 4, 4, 2, 2, 0, 0, 2, 2, 4, 4, 5, 3, 3, 1, 1, 1, 1, 3, 3, 2]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 2, 3, 3, 1, 1, 1, 1, 3, 3, 5, 4, 4, 2, 2, 0, 0, 2, 2, 4, 4, 3]
                    },
                    'magnetic': {
                        'denominator': [2, 20],
                        'numerator': [3, 4, 4, 2, 2, 0, 0, 2, 2, 4, 4, 5, 3, 3, 1, 1, 1, 1, 3, 3, 2]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 2, 3, 3, 1, 1, 1, 1, 3, 3, 5, 4, 4, 2, 2, 0, 0, 2, 2, 4, 4, 3]
                    }
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': 'B1',
            'terms': [
                {'irrep': 'A1', 'multiplicity': 1},
                {'irrep': 'B1', 'multiplicity': 1},
                {'irrep': 'B2', 'multiplicity': 2}
            ]
        },
        {
            'corepresentation': 'E1',
            'terms': [
                {'irrep': 'A1', 'multiplicity': 1},
                {'irrep': 'B2', 'multiplicity': 1},
                {'irrep': 'E2', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': 'E2',
            'terms': [
                {'irrep': 'A1', 'multiplicity': 1},
                {'irrep': 'B2', 'multiplicity': 1},
                {'irrep': 'E4', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': 'E3',
            'terms': [
                {'irrep': 'A1', 'multiplicity': 1},
                {'irrep': 'B2', 'multiplicity': 1},
                {'irrep': 'E6', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': 'E4',
            'terms': [
                {'irrep': 'A1', 'multiplicity': 1},
                {'irrep': 'B2', 'multiplicity': 1},
                {'irrep': 'E8', 'multiplicity': 1}
            ]
        }
    ],
    'orbifold': {
        'G': 'rotation/D10d#/orbifold',
        'H': 'rotation/D10#/orbifold',
        'images': {
            'axial_even': {'reason': 'outside-the-catalogue', 'value': None},
            'axial_odd': 'rotation/D10d#/orbifold',
            'polar_even': 'rotation/D10d#/orbifold',
            'polar_odd': {'reason': 'outside-the-catalogue', 'value': None}
        }
    },
    'permutation_representations': 'rotation/D10d#/permutation_representations',
    'representative': 20,
    'schema': 'point-group-atlas/magnetic/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'C10', 'elements': [1, 2], 'sign': 1},
        {'class': 'C5', 'elements': [3, 4], 'sign': 1},
        {'class': 'C103', 'elements': [5, 6], 'sign': 1},
        {'class': 'C52', 'elements': [7, 8], 'sign': 1},
        {'class': 'C2', 'elements': [9], 'sign': 1},
        {'class': 'C2p', 'elements': [10, 11, 12, 13, 14, 15, 16, 17, 18, 19], 'sign': 1},
        {'class': 'S20', 'elements': [20, 21], 'sign': -1},
        {'class': 'S203', 'elements': [22, 23], 'sign': -1},
        {'class': 'S4', 'elements': [24, 25], 'sign': -1},
        {'class': 'S207', 'elements': [26, 27], 'sign': -1},
        {'class': 'S209', 'elements': [28, 29], 'sign': -1},
        {'class': 'sd', 'elements': [30, 31, 32, 33, 34, 35, 36, 37, 38, 39], 'sign': -1}
    ],
    'splitting': [
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A1',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'A1',
            'terms': [{'corepresentation': 'A1', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A2',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'A2',
            'terms': [{'corepresentation': 'A2', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A1',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'B1',
            'terms': [{'corepresentation': 'A1', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A2',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'B2',
            'terms': [{'corepresentation': 'A2', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                                    'i': 1
                                }
                            ]
                        },
                        {
                            'mu': 2,
                            'terms': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                                    'i': 2
                                }
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'E1',
            'terms': [{'corepresentation': 'E1', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E2',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                    'i': 1
                                }
                            ]
                        },
                        {
                            'mu': 2,
                            'terms': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                    'i': 2
                                }
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'E2',
            'terms': [{'corepresentation': 'E2', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E3',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                                    'i': 1
                                }
                            ]
                        },
                        {
                            'mu': 2,
                            'terms': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                                    'i': 2
                                }
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'E3',
            'terms': [{'corepresentation': 'E3', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E4',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E4',
            'terms': [{'corepresentation': 'E4', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(2,1),
                    'copy': 1,
                    'corepresentation': 'B1',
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
            'irrep': 'E5',
            'terms': [{'corepresentation': 'B1', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E4',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E6',
            'terms': [{'corepresentation': 'E4', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E3',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                                    'i': 1
                                }
                            ]
                        },
                        {
                            'mu': 2,
                            'terms': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                                    'i': 2
                                }
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'E7',
            'terms': [{'corepresentation': 'E3', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E2',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                    'i': 1
                                }
                            ]
                        },
                        {
                            'mu': 2,
                            'terms': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                                    'i': 2
                                }
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'E8',
            'terms': [{'corepresentation': 'E2', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                                    'i': 1
                                }
                            ]
                        },
                        {
                            'mu': 2,
                            'terms': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                                    'i': 2
                                }
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'E9',
            'terms': [{'corepresentation': 'E1', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'J_max': 10,
            'J_min': 0,
            'block_count': 67,
            'blocks': [
                {
                    'J': 0,
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E9', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'E2',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                    'm': -2
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                    'm': 2
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'E2',
                    'dim': 2,
                    'from': {'irrep': 'E8', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                    'm': -2
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                                    'm': 2
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'E3',
                    'dim': 2,
                    'from': {'irrep': 'E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                                    'm': -3
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                                    'm': 3
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E9', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'E2',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                    'm': -2
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                    'm': 2
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'E3',
                    'dim': 2,
                    'from': {'irrep': 'E7', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                                    'm': -3
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                                    'm': 3
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'E4',
                    'dim': 2,
                    'from': {'irrep': 'E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'm': -4}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'm': 4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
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
                    'corepresentation': 'B1',
                    'dim': 2,
                    'from': {'irrep': 'E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(-1,1), 'm': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [1, 1]}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'E2',
                    'dim': 2,
                    'from': {'irrep': 'E8', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                    'm': -2
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                                    'm': 2
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'E3',
                    'dim': 2,
                    'from': {'irrep': 'E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                                    'm': -3
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                                    'm': 3
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'E4',
                    'dim': 2,
                    'from': {'irrep': 'E6', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'm': -4}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'm': 4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'corepresentation': 'B1',
                    'dim': 2,
                    'from': {'irrep': 'E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [{'e': Rational(-1,1), 'm': 5}, {'e': Rational(1,1), 'm': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E9', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'E2',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                    'm': -2
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                    'm': 2
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'E3',
                    'dim': 2,
                    'from': {'irrep': 'E7', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                                    'm': -3
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                                    'm': 3
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'E4',
                    'dim': 2,
                    'from': {'irrep': 'E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'm': -4}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'm': 4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'E4',
                    'dim': 2,
                    'from': {'irrep': 'E6', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'm': 6}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'm': -6}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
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
                    'corepresentation': 'B1',
                    'dim': 2,
                    'from': {'irrep': 'E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(-1,1), 'm': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [1, 1]}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'E2',
                    'dim': 2,
                    'from': {'irrep': 'E8', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                    'm': -2
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                                    'm': 2
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'E3',
                    'dim': 2,
                    'from': {'irrep': 'E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                                    'm': -3
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                                    'm': 3
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'E3',
                    'dim': 2,
                    'from': {'irrep': 'E7', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,40))), 'm': 7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,40))), 'm': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'E4',
                    'dim': 2,
                    'from': {'irrep': 'E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'm': 6}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))), 'm': -6}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'E4',
                    'dim': 2,
                    'from': {'irrep': 'E6', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'm': -4}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'm': 4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': 'B1',
                    'dim': 2,
                    'from': {'irrep': 'E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [{'e': Rational(-1,1), 'm': 5}, {'e': Rational(1,1), 'm': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E9', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E2',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                    'm': -2
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                    'm': 2
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E2',
                    'dim': 2,
                    'from': {'irrep': 'E8', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'm': 8}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'm': -8}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E3',
                    'dim': 2,
                    'from': {'irrep': 'E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,40))), 'm': 7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,40))), 'm': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E3',
                    'dim': 2,
                    'from': {'irrep': 'E7', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                                    'm': -3
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                                    'm': 3
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E4',
                    'dim': 2,
                    'from': {'irrep': 'E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'm': -4}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'm': 4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E4',
                    'dim': 2,
                    'from': {'irrep': 'E6', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'm': 6}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'm': -6}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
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
                    'corepresentation': 'B1',
                    'dim': 2,
                    'from': {'irrep': 'E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(-1,1), 'm': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [1, 1]}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E9', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(9,40))), 'm': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(9,40))), 'm': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'E2',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'm': 8}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,5))), 'm': -8}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'E2',
                    'dim': 2,
                    'from': {'irrep': 'E8', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                    'm': -2
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                                    'm': 2
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'E3',
                    'dim': 2,
                    'from': {'irrep': 'E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                                    'm': -3
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                                    'm': 3
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'E3',
                    'dim': 2,
                    'from': {'irrep': 'E7', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,40))), 'm': 7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(7,40))), 'm': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'E4',
                    'dim': 2,
                    'from': {'irrep': 'E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'm': 6}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,20))), 'm': -6}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'E4',
                    'dim': 2,
                    'from': {'irrep': 'E6', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'm': -4}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(2,5))), 'm': 4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 10, 'q': [1, 1]}, {'m': -10, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 10}, {'e': Rational(-1,1), 'm': -10}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'B1',
                    'dim': 2,
                    'from': {'irrep': 'E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [{'e': Rational(-1,1), 'm': 5}, {'e': Rational(1,1), 'm': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(9,40))), 'm': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(9,40))), 'm': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E9', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E2',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                    'm': -2
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                                    'm': 2
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E2',
                    'dim': 2,
                    'from': {'irrep': 'E8', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'm': 8}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,5))), 'm': -8}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E3',
                    'dim': 2,
                    'from': {'irrep': 'E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,40))), 'm': 7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(7,40))), 'm': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E3',
                    'dim': 2,
                    'from': {'irrep': 'E7', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                                    'm': -3
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                                    'm': 3
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E4',
                    'dim': 2,
                    'from': {'irrep': 'E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'm': -4}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(2,5))), 'm': 4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E4',
                    'dim': 2,
                    'from': {'irrep': 'E6', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'm': 6}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,20))), 'm': -6}],
                            'mu': 2
                        }
                    ]
                }
            ],
            'vector_count': 121
        },
        'from': 'rotation/D10d#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {'A1': 1, 'A2': 0, 'B1': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0},
            {'A1': 0, 'A2': 1, 'B1': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0},
            {'A1': 1, 'A2': 0, 'B1': 0, 'E1': 1, 'E2': 1, 'E3': 0, 'E4': 0},
            {'A1': 0, 'A2': 1, 'B1': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 0},
            {'A1': 1, 'A2': 0, 'B1': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1},
            {'A1': 0, 'A2': 1, 'B1': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1},
            {'A1': 1, 'A2': 0, 'B1': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 2}
        ],
        'u': [
            {'A1': 1, 'A2': 0, 'B1': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0},
            {'A1': 0, 'A2': 1, 'B1': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0},
            {'A1': 1, 'A2': 0, 'B1': 0, 'E1': 1, 'E2': 1, 'E3': 0, 'E4': 0},
            {'A1': 0, 'A2': 1, 'B1': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 0},
            {'A1': 1, 'A2': 0, 'B1': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1},
            {'A1': 0, 'A2': 1, 'B1': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1},
            {'A1': 1, 'A2': 0, 'B1': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 2}
        ]
    },
    'subduction_o3': 'rotation/D10#/subduction_o3',
    'subgroup_lattice': {
        'lattice': 'rotation/D10d#/subgroup_lattice',
        'nodes': [
            {'magnetic_type': 'I', 'node': 'n00', 'record': 'rotation/C1#', 'symbol': 'C_1'},
            {'magnetic_type': 'I', 'node': 'n01', 'record': 'rotation/C2#', 'symbol': 'C_2'},
            {'magnetic_type': 'I', 'node': 'n02', 'record': 'rotation/C2#', 'symbol': 'C_2'},
            {
                'magnetic_type': 'III',
                'node': 'n03',
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {'magnetic_type': 'I', 'node': 'n04', 'record': 'rotation/D2#', 'symbol': 'D_2'},
            {
                'magnetic_type': 'III',
                'node': 'n05',
                'record': 'magnetic/S4-C2#',
                'symbol': 'S_4(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n06',
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {'magnetic_type': 'I', 'node': 'n07', 'record': 'rotation/C5#', 'symbol': 'C_5'},
            {
                'magnetic_type': 'III',
                'node': 'n08',
                'record': 'magnetic/D2d-D2#',
                'symbol': 'D_2d(D_2)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {'magnetic_type': 'I', 'node': 'n09', 'record': 'rotation/C10#', 'symbol': 'C_10'},
            {'magnetic_type': 'I', 'node': 'n10', 'record': 'rotation/D5#', 'symbol': 'D_5'},
            {
                'magnetic_type': 'III',
                'node': 'n11',
                'record': 'magnetic/C5v-C5#',
                'symbol': 'C_5v(C_5)',
                'unitary': {'member': 0, 'node': 'n07'}
            },
            {'magnetic_type': 'I', 'node': 'n12', 'record': 'rotation/D10#', 'symbol': 'D_10'},
            {
                'magnetic_type': 'III',
                'node': 'n13',
                'record': 'magnetic/S20-C10#',
                'symbol': 'S_20(C_10)',
                'unitary': {'member': 0, 'node': 'n09'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n14',
                'record': 'magnetic/C10v-C10#',
                'symbol': 'C_10v(C_10)',
                'unitary': {'member': 0, 'node': 'n09'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n15',
                'record': 'magnetic/D10d-D10#',
                'symbol': 'D_10d(D_10)',
                'unitary': {'member': 0, 'node': 'n12'}
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A1',
            'symmetrized_cube': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A2',
            'symmetrized_cube': [{'corepresentation': 'A2', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2', 'multiplicity': 1}],
            'corepresentation': 'B1',
            'symmetrized_cube': [{'corepresentation': 'B1', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A1', 'multiplicity': 2},
                {'corepresentation': 'A2', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2', 'multiplicity': 1}],
            'corepresentation': 'E1',
            'symmetrized_cube': [
                {'corepresentation': 'E1', 'multiplicity': 1},
                {'corepresentation': 'E3', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1', 'multiplicity': 1},
                {'corepresentation': 'E2', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2', 'multiplicity': 1}],
            'corepresentation': 'E2',
            'symmetrized_cube': [
                {'corepresentation': 'E2', 'multiplicity': 1},
                {'corepresentation': 'E4', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1', 'multiplicity': 1},
                {'corepresentation': 'E4', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2', 'multiplicity': 1}],
            'corepresentation': 'E3',
            'symmetrized_cube': [
                {'corepresentation': 'E1', 'multiplicity': 1},
                {'corepresentation': 'E3', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1', 'multiplicity': 1},
                {'corepresentation': 'E4', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2', 'multiplicity': 1}],
            'corepresentation': 'E4',
            'symmetrized_cube': [
                {'corepresentation': 'E2', 'multiplicity': 1},
                {'corepresentation': 'E4', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1', 'multiplicity': 1},
                {'corepresentation': 'E2', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/D10#/character_table/irreps',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 1, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 1, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A2',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'counts': {'1,1': 4, '1,2': 1, '1,3': 8, '2,1': 7, '2,2': 6, '3,1': 8},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 7, '1,3': 8, '2,1': 1, '2,2': 6, '3,1': 8},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'B1',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 8, '2,1': 3, '2,2': 11, '3,1': 8},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 8, '2,1': 3, '2,2': 11, '3,1': 8},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 3, '2,2': 11, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 3, '2,2': 11, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 3, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 3, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 7, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 7, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E2',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 3, '2,1': 3, '2,2': 6, '3,1': 3},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 3, '2,1': 1, '2,2': 6, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E3',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 4, '2,1': 5, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 4, '2,1': 5, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 6, '2,1': 5, '2,2': 6, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 6, '2,1': 1, '2,2': 6, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E4',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 1, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 1, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 7, '1,2': 7, '1,3': 17, '2,1': 7, '2,2': 23, '3,1': 17},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 7, '1,3': 17, '2,1': 7, '2,2': 23, '3,1': 17},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 8, '1,3': 7, '2,1': 7, '2,2': 23, '3,1': 7},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 7, '1,3': 7, '2,1': 8, '2,2': 23, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 20],
                    'numerator': [2, 1, 2, 1, 0, 0, 0, 0, 0, 1, 2, 2, 1, 0, 0, 0, 0, 0, 1, 2, 1, 2]
                },
                'axial_odd': {
                    'denominator': [2, 2, 20],
                    'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 3, 1, 1, 0, 0, 0, 0, 1, 1, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 20],
                    'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 3, 1, 1, 0, 0, 0, 0, 1, 1, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 20],
                    'numerator': [2, 1, 2, 1, 0, 0, 0, 0, 0, 1, 2, 2, 1, 0, 0, 0, 0, 0, 1, 2, 1, 2]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 12, '1,2': 17, '1,3': 33, '2,1': 17, '2,2': 43, '3,1': 33},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 17, '1,3': 33, '2,1': 17, '2,2': 43, '3,1': 33},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 16, '1,3': 20, '2,1': 17, '2,2': 43, '3,1': 20},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 17, '1,3': 20, '2,1': 16, '2,2': 43, '3,1': 20},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 20],
                    'numerator': [3, 2, 4, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 4, 2, 3]
                },
                'axial_odd': {
                    'denominator': [2, 2, 20],
                    'numerator': [3, 4, 4, 2, 2, 0, 0, 2, 2, 4, 4, 5, 3, 3, 1, 1, 1, 1, 3, 3, 2]
                },
                'polar_even': {
                    'denominator': [2, 2, 20],
                    'numerator': [3, 4, 4, 2, 2, 0, 0, 2, 2, 4, 4, 5, 3, 3, 1, 1, 1, 1, 3, 3, 2]
                },
                'polar_odd': {
                    'denominator': [2, 2, 20],
                    'numerator': [3, 2, 4, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 4, 2, 3]
                }
            }
        }
    ]
}
