# Oh-1p (O_h1'): data/json/Oh-1p.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['A1g', 'A2g', 'Eg', 'T1g', 'T2g', 'A1u', 'A2u', 'Eu', 'T1u', 'T2u'],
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
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'Eg',
                'couplings': [
                    {
                        'c': 'Eg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'T1g',
                'couplings': [
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'T2g',
                'couplings': [
                    {
                        'c': 'T2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/4/couplings/0',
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
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/5/couplings/0',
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
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'Eu',
                'couplings': [
                    {
                        'c': 'Eu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'T1u',
                'couplings': [
                    {
                        'c': 'T1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'T2u',
                'couplings': [
                    {
                        'c': 'T2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/9/couplings/0',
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
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'Eg',
                'couplings': [
                    {
                        'c': 'Eg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'T1g',
                'couplings': [
                    {
                        'c': 'T2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'T2g',
                'couplings': [
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/13/couplings/0',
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
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/14/couplings/0',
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
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'Eu',
                'couplings': [
                    {
                        'c': 'Eu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'T1u',
                'couplings': [
                    {
                        'c': 'T2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'T2u',
                'couplings': [
                    {
                        'c': 'T1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eg',
                'b': 'Eg',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/19/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'Eg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/19/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eg',
                'b': 'T1g',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'T1g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 3}, {'e': Rational(-1,1), 'i': 2, 'k': 3}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(6,1),
                        'c': 'T2g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 3},
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eg',
                'b': 'T2g',
                'couplings': [
                    {
                        'N': Rational(6,1),
                        'c': 'T1g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 3},
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'T2g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 3}, {'e': Rational(-1,1), 'i': 2, 'k': 3}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eg',
                'b': 'A1u',
                'couplings': [
                    {
                        'c': 'Eu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eg',
                'b': 'A2u',
                'couplings': [
                    {
                        'c': 'Eu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eg',
                'b': 'Eu',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/24/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'Eu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/24/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eg',
                'b': 'T1u',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'T1u',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 3}, {'e': Rational(-1,1), 'i': 2, 'k': 3}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(6,1),
                        'c': 'T2u',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 3},
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eg',
                'b': 'T2u',
                'couplings': [
                    {
                        'N': Rational(6,1),
                        'c': 'T1u',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 3},
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'T2u',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 3}, {'e': Rational(-1,1), 'i': 2, 'k': 3}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1g',
                'b': 'T1g',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(3,1),
                        'c': 'Eg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 3, 'k': 3}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 3, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/27/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/27/couplings/3',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1g',
                'b': 'T2g',
                'couplings': [
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(9,1),
                        'c': 'Eg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 3}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/28/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/28/couplings/3',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1g',
                'b': 'A1u',
                'couplings': [
                    {
                        'c': 'T1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1g',
                'b': 'A2u',
                'couplings': [
                    {
                        'c': 'T2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1g',
                'b': 'Eu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'T1u',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [{'e': Rational(-1,1), 'i': 3, 'k': 1}, {'e': Rational(-1,1), 'i': 3, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(6,1),
                        'c': 'T2u',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1},
                                    {'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1g',
                'b': 'T1u',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(3,1),
                        'c': 'Eu',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 3, 'k': 3}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 3, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/32/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/32/couplings/3',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1g',
                'b': 'T2u',
                'couplings': [
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(9,1),
                        'c': 'Eu',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 3}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/33/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/33/couplings/3',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T2g',
                'b': 'T2g',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(3,1),
                        'c': 'Eg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 3, 'k': 3}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 3, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/34/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/34/couplings/3',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T2g',
                'b': 'A1u',
                'couplings': [
                    {
                        'c': 'T2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T2g',
                'b': 'A2u',
                'couplings': [
                    {
                        'c': 'T1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T2g',
                'b': 'Eu',
                'couplings': [
                    {
                        'N': Rational(6,1),
                        'c': 'T1u',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1},
                                    {'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'T2u',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [{'e': Rational(-1,1), 'i': 3, 'k': 1}, {'e': Rational(-1,1), 'i': 3, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T2g',
                'b': 'T1u',
                'couplings': [
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(9,1),
                        'c': 'Eu',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 3}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/38/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/38/couplings/3',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T2g',
                'b': 'T2u',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(3,1),
                        'c': 'Eu',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 3, 'k': 3}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 3, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/39/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/39/couplings/3',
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
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/40/couplings/0',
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
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'Eu',
                'couplings': [
                    {
                        'c': 'Eg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'T1u',
                'couplings': [
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'T2u',
                'couplings': [
                    {
                        'c': 'T2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/44/couplings/0',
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
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'Eu',
                'couplings': [
                    {
                        'c': 'Eg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'T1u',
                'couplings': [
                    {
                        'c': 'T2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'T2u',
                'couplings': [
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eu',
                'b': 'Eu',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/49/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'Eg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/49/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eu',
                'b': 'T1u',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'T1g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 3}, {'e': Rational(-1,1), 'i': 2, 'k': 3}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(6,1),
                        'c': 'T2g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 3},
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eu',
                'b': 'T2u',
                'couplings': [
                    {
                        'N': Rational(6,1),
                        'c': 'T1g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 3},
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'T2g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 3}, {'e': Rational(-1,1), 'i': 2, 'k': 3}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1u',
                'b': 'T1u',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(3,1),
                        'c': 'Eg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 3, 'k': 3}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 3, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/52/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/52/couplings/3',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1u',
                'b': 'T2u',
                'couplings': [
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(9,1),
                        'c': 'Eg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 3}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/53/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/53/couplings/3',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T2u',
                'b': 'T2u',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(3,1),
                        'c': 'Eg',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 3, 'k': 3}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 3, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/54/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/Oh#/clebsch_gordan/products/54/couplings/3',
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
                Rational(1,1),
                Rational(1,1),
                Rational(1,1)
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1)
            ],
            [
                Rational(2,1),
                Rational(0,1),
                Rational(-1,1),
                Rational(2,1),
                Rational(0,1),
                Rational(2,1),
                Rational(0,1),
                Rational(-1,1),
                Rational(2,1),
                Rational(0,1)
            ],
            [
                Rational(3,1),
                Rational(1,1),
                Rational(0,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(3,1),
                Rational(1,1),
                Rational(0,1),
                Rational(-1,1),
                Rational(-1,1)
            ],
            [
                Rational(3,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(3,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(-1,1),
                Rational(1,1)
            ],
            [
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1)
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1)
            ],
            [
                Rational(2,1),
                Rational(0,1),
                Rational(-1,1),
                Rational(2,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(1,1),
                Rational(-2,1),
                Rational(0,1)
            ],
            [
                Rational(3,1),
                Rational(1,1),
                Rational(0,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-3,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(1,1),
                Rational(1,1)
            ],
            [
                Rational(3,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-3,1),
                Rational(1,1),
                Rational(0,1),
                Rational(1,1),
                Rational(-1,1)
            ]
        ],
        'classes': [['E'], ['C4'], ['C3'], ['C23'], ['C26'], ['i'], ['S4'], ['S6'], ['sh'], ['sd']],
        'rows': [['A1g'], ['A2g'], ['Eg'], ['T1g'], ['T2g'], ['A1u'], ['A2u'], ['Eu'], ['T1u'], ['T2u']]
    },
    'corepresentations': [
        {
            'N': 'rotation/Oh#/clebsch_gordan/products/0/couplings/0',
            'case': 'a',
            'irrep': 'A1g'
        },
        {
            'N': 'rotation/Oh#/clebsch_gordan/products/10/couplings/0',
            'case': 'a',
            'irrep': 'A2g'
        },
        {
            'N': 'rotation/Oh#/clebsch_gordan/products/19/couplings/0',
            'case': 'a',
            'irrep': 'Eg'
        },
        {
            'N': 'rotation/Oh#/clebsch_gordan/products/27/couplings/0',
            'case': 'a',
            'irrep': 'T1g'
        },
        {
            'N': 'rotation/Oh#/clebsch_gordan/products/34/couplings/0',
            'case': 'a',
            'irrep': 'T2g'
        },
        {
            'N': 'rotation/Oh#/clebsch_gordan/products/40/couplings/0',
            'case': 'a',
            'irrep': 'A1u'
        },
        {
            'N': 'rotation/Oh#/clebsch_gordan/products/45/couplings/0',
            'case': 'a',
            'irrep': 'A2u'
        },
        {
            'N': 'rotation/Oh#/clebsch_gordan/products/49/couplings/0',
            'case': 'a',
            'irrep': 'Eu'
        },
        {
            'N': 'rotation/Oh#/clebsch_gordan/products/52/couplings/0',
            'case': 'a',
            'irrep': 'T1u'
        },
        {
            'N': 'rotation/Oh#/clebsch_gordan/products/54/couplings/0',
            'case': 'a',
            'irrep': 'T2u'
        }
    ],
    'fusion': {
        'corepresentations': ['A1g', 'A2g', 'Eg', 'T1g', 'T2g', 'A1u', 'A2u', 'Eu', 'T1u', 'T2u'],
        'products': [
            {'a': 'A1g', 'b': 'A1g', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A2g', 'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'Eg', 'terms': [{'corepresentation': 'Eg', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'T1g', 'terms': [{'corepresentation': 'T1g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'T2g', 'terms': [{'corepresentation': 'T2g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A1u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A2u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'Eu', 'terms': [{'corepresentation': 'Eu', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'T1u', 'terms': [{'corepresentation': 'T1u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'T2u', 'terms': [{'corepresentation': 'T2u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A2g', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'Eg', 'terms': [{'corepresentation': 'Eg', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'T1g', 'terms': [{'corepresentation': 'T2g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'T2g', 'terms': [{'corepresentation': 'T1g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A1u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A2u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'Eu', 'terms': [{'corepresentation': 'Eu', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'T1u', 'terms': [{'corepresentation': 'T2u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'T2u', 'terms': [{'corepresentation': 'T1u', 'multiplicity': 1}]},
            {
                'a': 'Eg',
                'b': 'Eg',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'Eg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Eg',
                'b': 'T1g',
                'terms': [
                    {'corepresentation': 'T1g', 'multiplicity': 1},
                    {'corepresentation': 'T2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Eg',
                'b': 'T2g',
                'terms': [
                    {'corepresentation': 'T1g', 'multiplicity': 1},
                    {'corepresentation': 'T2g', 'multiplicity': 1}
                ]
            },
            {'a': 'Eg', 'b': 'A1u', 'terms': [{'corepresentation': 'Eu', 'multiplicity': 1}]},
            {'a': 'Eg', 'b': 'A2u', 'terms': [{'corepresentation': 'Eu', 'multiplicity': 1}]},
            {
                'a': 'Eg',
                'b': 'Eu',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'Eu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Eg',
                'b': 'T1u',
                'terms': [
                    {'corepresentation': 'T1u', 'multiplicity': 1},
                    {'corepresentation': 'T2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Eg',
                'b': 'T2u',
                'terms': [
                    {'corepresentation': 'T1u', 'multiplicity': 1},
                    {'corepresentation': 'T2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T1g',
                'b': 'T1g',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'Eg', 'multiplicity': 1},
                    {'corepresentation': 'T1g', 'multiplicity': 1},
                    {'corepresentation': 'T2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T1g',
                'b': 'T2g',
                'terms': [
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'Eg', 'multiplicity': 1},
                    {'corepresentation': 'T1g', 'multiplicity': 1},
                    {'corepresentation': 'T2g', 'multiplicity': 1}
                ]
            },
            {'a': 'T1g', 'b': 'A1u', 'terms': [{'corepresentation': 'T1u', 'multiplicity': 1}]},
            {'a': 'T1g', 'b': 'A2u', 'terms': [{'corepresentation': 'T2u', 'multiplicity': 1}]},
            {
                'a': 'T1g',
                'b': 'Eu',
                'terms': [
                    {'corepresentation': 'T1u', 'multiplicity': 1},
                    {'corepresentation': 'T2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T1g',
                'b': 'T1u',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'Eu', 'multiplicity': 1},
                    {'corepresentation': 'T1u', 'multiplicity': 1},
                    {'corepresentation': 'T2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T1g',
                'b': 'T2u',
                'terms': [
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'Eu', 'multiplicity': 1},
                    {'corepresentation': 'T1u', 'multiplicity': 1},
                    {'corepresentation': 'T2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T2g',
                'b': 'T2g',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'Eg', 'multiplicity': 1},
                    {'corepresentation': 'T1g', 'multiplicity': 1},
                    {'corepresentation': 'T2g', 'multiplicity': 1}
                ]
            },
            {'a': 'T2g', 'b': 'A1u', 'terms': [{'corepresentation': 'T2u', 'multiplicity': 1}]},
            {'a': 'T2g', 'b': 'A2u', 'terms': [{'corepresentation': 'T1u', 'multiplicity': 1}]},
            {
                'a': 'T2g',
                'b': 'Eu',
                'terms': [
                    {'corepresentation': 'T1u', 'multiplicity': 1},
                    {'corepresentation': 'T2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T2g',
                'b': 'T1u',
                'terms': [
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'Eu', 'multiplicity': 1},
                    {'corepresentation': 'T1u', 'multiplicity': 1},
                    {'corepresentation': 'T2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T2g',
                'b': 'T2u',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'Eu', 'multiplicity': 1},
                    {'corepresentation': 'T1u', 'multiplicity': 1},
                    {'corepresentation': 'T2u', 'multiplicity': 1}
                ]
            },
            {'a': 'A1u', 'b': 'A1u', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A1u', 'b': 'A2u', 'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]},
            {'a': 'A1u', 'b': 'Eu', 'terms': [{'corepresentation': 'Eg', 'multiplicity': 1}]},
            {'a': 'A1u', 'b': 'T1u', 'terms': [{'corepresentation': 'T1g', 'multiplicity': 1}]},
            {'a': 'A1u', 'b': 'T2u', 'terms': [{'corepresentation': 'T2g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'A2u', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'Eu', 'terms': [{'corepresentation': 'Eg', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'T1u', 'terms': [{'corepresentation': 'T2g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'T2u', 'terms': [{'corepresentation': 'T1g', 'multiplicity': 1}]},
            {
                'a': 'Eu',
                'b': 'Eu',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'Eg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Eu',
                'b': 'T1u',
                'terms': [
                    {'corepresentation': 'T1g', 'multiplicity': 1},
                    {'corepresentation': 'T2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Eu',
                'b': 'T2u',
                'terms': [
                    {'corepresentation': 'T1g', 'multiplicity': 1},
                    {'corepresentation': 'T2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T1u',
                'b': 'T1u',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'Eg', 'multiplicity': 1},
                    {'corepresentation': 'T1g', 'multiplicity': 1},
                    {'corepresentation': 'T2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T1u',
                'b': 'T2u',
                'terms': [
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'Eg', 'multiplicity': 1},
                    {'corepresentation': 'T1g', 'multiplicity': 1},
                    {'corepresentation': 'T2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T2u',
                'b': 'T2u',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'Eg', 'multiplicity': 1},
                    {'corepresentation': 'T1g', 'multiplicity': 1},
                    {'corepresentation': 'T2g', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/Oh#',
        'abstract_type': 'Z_2 x Z_2 x S_4',
        'alternative_names': [{'source': 'ChenGuLiuWen2013', 'symbol': 'O_h x Z_2^T'}],
        'centralizer': {'normalizer_index': 24, 'symbol': "C_i1'"},
        'gap_smallgroup_id': [96, 226],
        'hermann_mauguin': "m-3m1'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/O#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/Oh#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/Oh#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/Oh#'
            }
        },
        'magnetic_type': 'II',
        'normalizer': {'index': 1, 'symbol': "O_h1'"},
        'preimage': 'magnetic-double/2Oh-1p#',
        'symbol': "O_h1'",
        'symmetry_number': 'rotation/Oh#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/Oh#/subduction_basis',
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
                'case': 'a',
                'complete': True,
                'corepresentation': 'Eg',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '3,0'},
                            {'e': Rational(1,1), 'exponents': '0,3'}
                        ],
                        'degree': 3
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/Oh#/subduction_unitary/levels/0/symmetric/generating_function/denominator',
                    'numerator': 'rotation/Oh#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'conjugator': 'rotation/Oh#/subduction_unitary/levels/1/chain/image/conjugator',
                'corepresentation': 'T1g',
                'dim': 3,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                    {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 4},
                    {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 6},
                    {'components': [{'e': Rational(1,1), 'generator': 4}], 'degree': 9}
                ],
                'hilbert_series': {
                    'denominator': 'rotation/Oh#/subduction_unitary/levels/1/symmetric/generating_function/denominator',
                    'numerator': 'rotation/Oh#/subduction_unitary/levels/1/symmetric/generating_function/numerators/0/coefficients'
                },
                'ring': 'rotation/O#/invariants'
            },
            {
                'case': 'a',
                'complete': True,
                'conjugator': 'rotation/Oh#/subduction_unitary/levels/2/chain/image/conjugator',
                'corepresentation': 'T2g',
                'dim': 3,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                    {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 3},
                    {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 4}
                ],
                'hilbert_series': {
                    'denominator': 'rotation/Oh#/subduction_unitary/levels/2/symmetric/generating_function/denominator',
                    'numerator': 'rotation/Oh#/subduction_unitary/levels/2/symmetric/generating_function/numerators/0/coefficients'
                },
                'ring': 'rotation/Td#/invariants'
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
                'case': 'a',
                'complete': True,
                'corepresentation': 'Eu',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '6,0'},
                            {'e': Rational(1,1), 'exponents': '0,6'}
                        ],
                        'degree': 6
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/Oh#/subduction_unitary/levels/3/symmetric/generating_function/denominator',
                    'numerator': 'rotation/Oh#/subduction_unitary/levels/3/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'conjugator': 'rotation/Oh#/subduction_unitary/levels/4/chain/image/conjugator',
                'corepresentation': 'T1u',
                'dim': 3,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                    {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 4},
                    {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 6}
                ],
                'hilbert_series': {
                    'denominator': 'rotation/Oh#/subduction_unitary/levels/4/symmetric/generating_function/denominator',
                    'numerator': 'rotation/Oh#/subduction_unitary/levels/4/symmetric/generating_function/numerators/0/coefficients'
                },
                'ring': 'rotation/Oh#/invariants'
            },
            {
                'case': 'a',
                'complete': True,
                'conjugator': 'rotation/Oh#/subduction_unitary/levels/5/chain/image/conjugator',
                'corepresentation': 'T2u',
                'dim': 3,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                    {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 4},
                    {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 6}
                ],
                'hilbert_series': {
                    'denominator': 'rotation/Oh#/subduction_unitary/levels/5/symmetric/generating_function/denominator',
                    'numerator': 'rotation/Oh#/subduction_unitary/levels/5/symmetric/generating_function/numerators/0/coefficients'
                },
                'ring': 'rotation/Oh#/invariants'
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/Oh#/subduction_o3/parities/g/table/0/A1g'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/Oh#/subduction_o3/parities/u/table/1/A1g'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/Oh#/subduction_o3/parities/g/table/2/A1g'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/Oh#/subduction_o3/parities/u/table/3/A1g'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/Oh#/subduction_o3/parities/g/table/4/A1g'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/Oh#/subduction_o3/parities/u/table/0/A1g'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/Oh#/subduction_o3/parities/g/table/1/A1g'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/Oh#/subduction_o3/parities/u/table/2/A1g'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/Oh#/subduction_o3/parities/g/table/3/A1g'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/Oh#/subduction_o3/parities/u/table/4/A1g'
            }
        ],
        'rings': {
            'axial_even': 'rotation/O#/invariants',
            'axial_odd': 'rotation/Oh#/invariants',
            'polar_even': 'rotation/Oh#/invariants',
            'polar_odd': 'rotation/Oh#/invariants'
        },
        'two_vectors': {
            'counts': [
                {'a': 1, 'b': 1, 'count': 0},
                {'a': 1, 'b': 2, 'count': 0},
                {'a': 1, 'b': 3, 'count': 0},
                {'a': 1, 'b': 4, 'count': 0},
                {'a': 1, 'b': 5, 'count': 0},
                {'a': 2, 'b': 1, 'count': 0},
                {'a': 2, 'b': 2, 'count': 3},
                {'a': 2, 'b': 3, 'count': 0},
                {'a': 2, 'b': 4, 'count': 6},
                {'a': 3, 'b': 1, 'count': 0},
                {'a': 3, 'b': 2, 'count': 0},
                {'a': 3, 'b': 3, 'count': 0},
                {'a': 4, 'b': 1, 'count': 0},
                {'a': 4, 'b': 2, 'count': 6},
                {'a': 5, 'b': 1, 'count': 0}
            ],
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': 'rotation/Oh#/invariants/vector_pairs/1/polynomials'
        },
        'vector_pairs': [
            {
                'counts': 'rotation/Oh#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/Oh#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 3},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 6},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 6},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': 'rotation/Oh#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/Oh#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/Oh#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/Oh#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/Oh#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/Oh#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/Oh#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 3},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 6},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 6},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': 'rotation/Oh#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/Oh#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/Oh#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 1},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 3},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 6},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 1},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 6},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['axial_even', 'axial_odd'],
                'polynomials': 'rotation/Oh#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/Oh#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/Oh#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/Oh-1p.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A1g',
                'operators': {'even': [{'corepresentation': 'A1g', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [4, 6], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [4, 6], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A2g',
                'operators': {'even': [{'corepresentation': 'A1g', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [4, 6], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [4, 6], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'Eg',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 0,
                    'first_rank_splitting': {'even': 2, 'odd': 3},
                    'g_matrix_rank': 0,
                    'octupolar': 1,
                    'operator_span': 0,
                    'splits_first_order': {'electric': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [4, 6], 'numerator': [0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [4, 6], 'numerator': [0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 3,
                'kramers': False,
                'level': 'T1g',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'multiplicity': 1},
                        {'corepresentation': 'T2g', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'T1g', 'multiplicity': 1}]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 3,
                'kramers': False,
                'level': 'T2g',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'multiplicity': 1},
                        {'corepresentation': 'T2g', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'T1g', 'multiplicity': 1}]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A1u',
                'operators': {'even': [{'corepresentation': 'A1g', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [4, 6], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [4, 6], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A2u',
                'operators': {'even': [{'corepresentation': 'A1g', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [4, 6], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [4, 6], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'Eu',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 0,
                    'first_rank_splitting': {'even': 2, 'odd': 3},
                    'g_matrix_rank': 0,
                    'octupolar': 1,
                    'operator_span': 0,
                    'splits_first_order': {'electric': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [4, 6], 'numerator': [0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [4, 6], 'numerator': [0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 3,
                'kramers': False,
                'level': 'T1u',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'multiplicity': 1},
                        {'corepresentation': 'T2g', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'T1g', 'multiplicity': 1}]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 3,
                'kramers': False,
                'level': 'T2u',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'multiplicity': 1},
                        {'corepresentation': 'T2g', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'T1g', 'multiplicity': 1}]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'multiplicity': 1},
                        {'corepresentation': 'T2g', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'T1g', 'multiplicity': 1}]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 2},
                        {'corepresentation': 'Eg', 'multiplicity': 2},
                        {'corepresentation': 'T1g', 'multiplicity': 1},
                        {'corepresentation': 'T2g', 'multiplicity': 2}
                    ],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'T1g', 'multiplicity': 2},
                        {'corepresentation': 'T2g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 6,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 0, 4, 0, 7]},
                    'electric-toroidal': {'count': [0, 1, 0, 3, 0]},
                    'magnetic': {'count': [0, 2, 0, 4, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 3]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [2, 0, 2, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 1, 0, 2, 0, 2]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 2, 0, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 1, 0, 2, 0, 2]}
                }
            }
        ]
    },
    'permutation_representations': 'rotation/Oh#/permutation_representations',
    'schema': 'point-group-atlas/magnetic/group/1',
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {
                'A1g': 1,
                'A1u': 0,
                'A2g': 0,
                'A2u': 0,
                'Eg': 0,
                'Eu': 0,
                'T1g': 0,
                'T1u': 0,
                'T2g': 0,
                'T2u': 0
            },
            {
                'A1g': 0,
                'A1u': 0,
                'A2g': 0,
                'A2u': 0,
                'Eg': 0,
                'Eu': 0,
                'T1g': 1,
                'T1u': 0,
                'T2g': 0,
                'T2u': 0
            },
            {
                'A1g': 0,
                'A1u': 0,
                'A2g': 0,
                'A2u': 0,
                'Eg': 1,
                'Eu': 0,
                'T1g': 0,
                'T1u': 0,
                'T2g': 1,
                'T2u': 0
            },
            {
                'A1g': 0,
                'A1u': 0,
                'A2g': 1,
                'A2u': 0,
                'Eg': 0,
                'Eu': 0,
                'T1g': 1,
                'T1u': 0,
                'T2g': 1,
                'T2u': 0
            },
            {
                'A1g': 1,
                'A1u': 0,
                'A2g': 0,
                'A2u': 0,
                'Eg': 1,
                'Eu': 0,
                'T1g': 1,
                'T1u': 0,
                'T2g': 1,
                'T2u': 0
            },
            {
                'A1g': 0,
                'A1u': 0,
                'A2g': 0,
                'A2u': 0,
                'Eg': 1,
                'Eu': 0,
                'T1g': 2,
                'T1u': 0,
                'T2g': 1,
                'T2u': 0
            },
            {
                'A1g': 1,
                'A1u': 0,
                'A2g': 1,
                'A2u': 0,
                'Eg': 1,
                'Eu': 0,
                'T1g': 1,
                'T1u': 0,
                'T2g': 2,
                'T2u': 0
            }
        ],
        'u': [
            {
                'A1g': 0,
                'A1u': 1,
                'A2g': 0,
                'A2u': 0,
                'Eg': 0,
                'Eu': 0,
                'T1g': 0,
                'T1u': 0,
                'T2g': 0,
                'T2u': 0
            },
            {
                'A1g': 0,
                'A1u': 0,
                'A2g': 0,
                'A2u': 0,
                'Eg': 0,
                'Eu': 0,
                'T1g': 0,
                'T1u': 1,
                'T2g': 0,
                'T2u': 0
            },
            {
                'A1g': 0,
                'A1u': 0,
                'A2g': 0,
                'A2u': 0,
                'Eg': 0,
                'Eu': 1,
                'T1g': 0,
                'T1u': 0,
                'T2g': 0,
                'T2u': 1
            },
            {
                'A1g': 0,
                'A1u': 0,
                'A2g': 0,
                'A2u': 1,
                'Eg': 0,
                'Eu': 0,
                'T1g': 0,
                'T1u': 1,
                'T2g': 0,
                'T2u': 1
            },
            {
                'A1g': 0,
                'A1u': 1,
                'A2g': 0,
                'A2u': 0,
                'Eg': 0,
                'Eu': 1,
                'T1g': 0,
                'T1u': 1,
                'T2g': 0,
                'T2u': 1
            },
            {
                'A1g': 0,
                'A1u': 0,
                'A2g': 0,
                'A2u': 0,
                'Eg': 0,
                'Eu': 1,
                'T1g': 0,
                'T1u': 2,
                'T2g': 0,
                'T2u': 1
            },
            {
                'A1g': 0,
                'A1u': 1,
                'A2g': 0,
                'A2u': 1,
                'Eg': 0,
                'Eu': 1,
                'T1g': 0,
                'T1u': 1,
                'T2g': 0,
                'T2u': 2
            }
        ]
    },
    'subduction_o3': 'rotation/Oh#/subduction_o3',
    'subgroup_lattice': {
        'nodes': [
            {
                'centralizer': 'n130',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n130',
                'order': 1,
                'record': 'rotation/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n122',
                'class_size': 3,
                'covers': ['n00'],
                'id': 'n01',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n122',
                'order': 2,
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n00'],
                'id': 'n02',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n105',
                'order': 2,
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': 'n130',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n130',
                'order': 2,
                'record': 'rotation/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n122',
                'class_size': 3,
                'covers': ['n00'],
                'id': 'n04',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n122',
                'order': 2,
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n00'],
                'id': 'n05',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n105',
                'order': 2,
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': 'n130',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n06',
                'magnetic_type': 'II',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n130',
                'order': 2,
                'record': 'magnetic/C1-1p#',
                'symbol': "C_11'"
            },
            {
                'centralizer': 'n122',
                'class_size': 3,
                'covers': ['n00'],
                'id': 'n07',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n122',
                'order': 2,
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n00'],
                'id': 'n08',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n105',
                'order': 2,
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n130',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n09',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n130',
                'order': 2,
                'record': 'magnetic/S2-C1#',
                'symbol': 'S_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n122',
                'class_size': 3,
                'covers': ['n00'],
                'id': 'n10',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n122',
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n00'],
                'id': 'n11',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n105',
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n94',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n12',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n118',
                'order': 3,
                'record': 'rotation/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n101',
                'class_size': 3,
                'covers': ['n01'],
                'id': 'n13',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n122',
                'order': 4,
                'record': 'rotation/C4#',
                'symbol': 'C_4'
            },
            {
                'centralizer': 'n103',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n14',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n130',
                'order': 4,
                'record': 'rotation/D2#',
                'symbol': 'D_2'
            },
            {
                'centralizer': 'n105',
                'class_size': 3,
                'covers': ['n01', 'n02'],
                'id': 'n15',
                'magnetic_type': 'I',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n122',
                'order': 4,
                'record': 'rotation/D2#',
                'symbol': 'D_2'
            },
            {
                'centralizer': 'n122',
                'class_size': 3,
                'covers': ['n01', 'n03', 'n04'],
                'id': 'n16',
                'magnetic_type': 'I',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n122',
                'order': 4,
                'record': 'rotation/C2h#',
                'symbol': 'C_2h'
            },
            {
                'centralizer': 'n101',
                'class_size': 3,
                'covers': ['n01'],
                'id': 'n17',
                'magnetic_type': 'I',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n122',
                'order': 4,
                'record': 'rotation/S4#',
                'symbol': 'S_4'
            },
            {
                'centralizer': 'n103',
                'class_size': 3,
                'covers': ['n01', 'n04'],
                'id': 'n18',
                'magnetic_type': 'I',
                'node': 'n12',
                'normal': False,
                'normalizer': 'n122',
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': 'n105',
                'class_size': 3,
                'covers': ['n01', 'n05'],
                'id': 'n19',
                'magnetic_type': 'I',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n122',
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n02', 'n03', 'n05'],
                'id': 'n20',
                'magnetic_type': 'I',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n105',
                'order': 4,
                'record': 'rotation/C2h#',
                'symbol': 'C_2h'
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n02', 'n04', 'n05'],
                'id': 'n21',
                'magnetic_type': 'I',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n105',
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': 'n122',
                'class_size': 3,
                'covers': ['n01', 'n06', 'n07'],
                'id': 'n22',
                'magnetic_type': 'II',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n122',
                'order': 4,
                'record': 'magnetic/C2-1p#',
                'symbol': "C_21'"
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n02', 'n06', 'n08'],
                'id': 'n23',
                'magnetic_type': 'II',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n105',
                'order': 4,
                'record': 'magnetic/C2-1p#',
                'symbol': "C_21'"
            },
            {
                'centralizer': 'n130',
                'class_size': 1,
                'covers': ['n03', 'n06', 'n09'],
                'id': 'n24',
                'magnetic_type': 'II',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n130',
                'order': 4,
                'record': 'magnetic/S2-1p#',
                'symbol': "S_21'"
            },
            {
                'centralizer': 'n122',
                'class_size': 3,
                'covers': ['n04', 'n06', 'n10'],
                'id': 'n25',
                'magnetic_type': 'II',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n122',
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n05', 'n06', 'n11'],
                'id': 'n26',
                'magnetic_type': 'II',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n105',
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': 'n101',
                'class_size': 3,
                'covers': ['n01'],
                'id': 'n27',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n122',
                'order': 4,
                'record': 'magnetic/C4-C2#',
                'symbol': 'C_4(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n103',
                'class_size': 3,
                'covers': ['n01', 'n07'],
                'id': 'n28',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n122',
                'order': 4,
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n105',
                'class_size': 3,
                'covers': ['n01', 'n08'],
                'id': 'n29',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n122',
                'order': 4,
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n02', 'n07', 'n08'],
                'id': 'n30',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n105',
                'order': 4,
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 3, 'node': 'n02'}
            },
            {
                'centralizer': 'n122',
                'class_size': 3,
                'covers': ['n01', 'n09', 'n10'],
                'id': 'n31',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n122',
                'order': 4,
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n122',
                'class_size': 3,
                'covers': ['n03', 'n07', 'n10'],
                'id': 'n32',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n122',
                'order': 4,
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'member': 0, 'node': 'n03'}
            },
            {
                'centralizer': 'n122',
                'class_size': 3,
                'covers': ['n04', 'n07', 'n09'],
                'id': 'n33',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n122',
                'order': 4,
                'record': 'magnetic/C2h-C1v#',
                'symbol': 'C_2h(C_1v)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'centralizer': 'n101',
                'class_size': 3,
                'covers': ['n01'],
                'id': 'n34',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n122',
                'order': 4,
                'record': 'magnetic/S4-C2#',
                'symbol': 'S_4(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n103',
                'class_size': 3,
                'covers': ['n01', 'n10'],
                'id': 'n35',
                'magnetic_type': 'III',
                'node': 'n12',
                'normal': False,
                'normalizer': 'n122',
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n103',
                'class_size': 6,
                'covers': ['n04', 'n07', 'n10'],
                'id': 'n36',
                'magnetic_type': 'III',
                'node': 'n12',
                'normal': False,
                'normalizer': 'n103',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 1, 'node': 'n04'}
            },
            {
                'centralizer': 'n105',
                'class_size': 3,
                'covers': ['n01', 'n11'],
                'id': 'n37',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n122',
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n05', 'n07', 'n11'],
                'id': 'n38',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n105',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 3, 'node': 'n05'}
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n02', 'n09', 'n11'],
                'id': 'n39',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n105',
                'order': 4,
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'member': 0, 'node': 'n02'}
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n03', 'n08', 'n11'],
                'id': 'n40',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n105',
                'order': 4,
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'member': 0, 'node': 'n03'}
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n05', 'n08', 'n09'],
                'id': 'n41',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n105',
                'order': 4,
                'record': 'magnetic/C2h-C1v#',
                'symbol': 'C_2h(C_1v)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n02', 'n10', 'n11'],
                'id': 'n42',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n105',
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n02'}
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n04', 'n08', 'n11'],
                'id': 'n43',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n105',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 1, 'node': 'n04'}
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n05', 'n08', 'n10'],
                'id': 'n44',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n105',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 4, 'node': 'n05'}
            },
            {
                'centralizer': 'n24',
                'class_size': 4,
                'covers': ['n02', 'n12'],
                'id': 'n45',
                'magnetic_type': 'I',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n118',
                'order': 6,
                'record': 'rotation/D3#',
                'symbol': 'D_3'
            },
            {
                'centralizer': 'n94',
                'class_size': 4,
                'covers': ['n03', 'n12'],
                'id': 'n46',
                'magnetic_type': 'I',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n118',
                'order': 6,
                'record': 'rotation/S6#',
                'symbol': 'S_6'
            },
            {
                'centralizer': 'n24',
                'class_size': 4,
                'covers': ['n05', 'n12'],
                'id': 'n47',
                'magnetic_type': 'I',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n118',
                'order': 6,
                'record': 'rotation/C3v#',
                'symbol': 'C_3v'
            },
            {
                'centralizer': 'n94',
                'class_size': 4,
                'covers': ['n06', 'n12'],
                'id': 'n48',
                'magnetic_type': 'II',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n118',
                'order': 6,
                'record': 'magnetic/C3-1p#',
                'symbol': "C_31'"
            },
            {
                'centralizer': 'n24',
                'class_size': 4,
                'covers': ['n08', 'n12'],
                'id': 'n49',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n118',
                'order': 6,
                'record': 'magnetic/D3-C3#',
                'symbol': 'D_3(C_3)',
                'unitary': {'member': 0, 'node': 'n06'}
            },
            {
                'centralizer': 'n94',
                'class_size': 4,
                'covers': ['n09', 'n12'],
                'id': 'n50',
                'magnetic_type': 'III',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n118',
                'order': 6,
                'record': 'magnetic/S6-C3#',
                'symbol': 'S_6(C_3)',
                'unitary': {'member': 0, 'node': 'n06'}
            },
            {
                'centralizer': 'n24',
                'class_size': 4,
                'covers': ['n11', 'n12'],
                'id': 'n51',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n118',
                'order': 6,
                'record': 'magnetic/C3v-C3#',
                'symbol': 'C_3v(C_3)',
                'unitary': {'member': 0, 'node': 'n06'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n13', 'n14', 'n15'],
                'id': 'n52',
                'magnetic_type': 'I',
                'node': 'n19',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'rotation/D4#',
                'symbol': 'D_4'
            },
            {
                'centralizer': 'n101',
                'class_size': 3,
                'covers': ['n13', 'n16', 'n17'],
                'id': 'n53',
                'magnetic_type': 'I',
                'node': 'n20',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'rotation/C4h#',
                'symbol': 'C_4h'
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n13', 'n18', 'n19'],
                'id': 'n54',
                'magnetic_type': 'I',
                'node': 'n21',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'rotation/C4v#',
                'symbol': 'C_4v'
            },
            {
                'centralizer': 'n103',
                'class_size': 1,
                'covers': ['n14', 'n16', 'n18'],
                'id': 'n55',
                'magnetic_type': 'I',
                'node': 'n22',
                'normal': True,
                'normalizer': 'n130',
                'order': 8,
                'record': 'rotation/D2h#',
                'symbol': 'D_2h'
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n14', 'n17', 'n19'],
                'id': 'n56',
                'magnetic_type': 'I',
                'node': 'n23',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'rotation/D2d#',
                'symbol': 'D_2d'
            },
            {
                'centralizer': 'n105',
                'class_size': 3,
                'covers': ['n15', 'n16', 'n19', 'n20', 'n21'],
                'id': 'n57',
                'magnetic_type': 'I',
                'node': 'n24',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'rotation/D2h#',
                'symbol': 'D_2h'
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n15', 'n17', 'n18'],
                'id': 'n58',
                'magnetic_type': 'I',
                'node': 'n25',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'rotation/D2d#',
                'symbol': 'D_2d'
            },
            {
                'centralizer': 'n101',
                'class_size': 3,
                'covers': ['n13', 'n22', 'n27'],
                'id': 'n59',
                'magnetic_type': 'II',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/C4-1p#',
                'symbol': "C_41'"
            },
            {
                'centralizer': 'n103',
                'class_size': 1,
                'covers': ['n14', 'n22', 'n28'],
                'id': 'n60',
                'magnetic_type': 'II',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n130',
                'order': 8,
                'record': 'magnetic/D2-1p#',
                'symbol': "D_21'"
            },
            {
                'centralizer': 'n105',
                'class_size': 3,
                'covers': ['n15', 'n22', 'n23', 'n29', 'n30'],
                'id': 'n61',
                'magnetic_type': 'II',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/D2-1p#',
                'symbol': "D_21'"
            },
            {
                'centralizer': 'n122',
                'class_size': 3,
                'covers': ['n16', 'n22', 'n24', 'n25', 'n31', 'n32', 'n33'],
                'id': 'n62',
                'magnetic_type': 'II',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/C2h-1p#',
                'symbol': "C_2h1'"
            },
            {
                'centralizer': 'n101',
                'class_size': 3,
                'covers': ['n17', 'n22', 'n34'],
                'id': 'n63',
                'magnetic_type': 'II',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/S4-1p#',
                'symbol': "S_41'"
            },
            {
                'centralizer': 'n103',
                'class_size': 3,
                'covers': ['n18', 'n22', 'n25', 'n35', 'n36'],
                'id': 'n64',
                'magnetic_type': 'II',
                'node': 'n12',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            },
            {
                'centralizer': 'n105',
                'class_size': 3,
                'covers': ['n19', 'n22', 'n26', 'n37', 'n38'],
                'id': 'n65',
                'magnetic_type': 'II',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n20', 'n23', 'n24', 'n26', 'n39', 'n40', 'n41'],
                'id': 'n66',
                'magnetic_type': 'II',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n105',
                'order': 8,
                'record': 'magnetic/C2h-1p#',
                'symbol': "C_2h1'"
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n21', 'n23', 'n25', 'n26', 'n42', 'n43', 'n44'],
                'id': 'n67',
                'magnetic_type': 'II',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n105',
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n13', 'n28', 'n29'],
                'id': 'n68',
                'magnetic_type': 'III',
                'node': 'n19',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/D4-C4#',
                'symbol': 'D_4(C_4)',
                'unitary': {'member': 0, 'node': 'n07'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n14', 'n27', 'n29'],
                'id': 'n69',
                'magnetic_type': 'III',
                'node': 'n19',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/D4-D2#',
                'symbol': 'D_4(D_2)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n15', 'n27', 'n28'],
                'id': 'n70',
                'magnetic_type': 'III',
                'node': 'n19',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/D4-D2#',
                'symbol': 'D_4(D_2)',
                'unitary': {'member': 0, 'node': 'n09'}
            },
            {
                'centralizer': 'n101',
                'class_size': 3,
                'covers': ['n13', 'n31', 'n34'],
                'id': 'n71',
                'magnetic_type': 'III',
                'node': 'n20',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/C4h-C4#',
                'symbol': 'C_4h(C_4)',
                'unitary': {'member': 0, 'node': 'n07'}
            },
            {
                'centralizer': 'n101',
                'class_size': 3,
                'covers': ['n16', 'n27', 'n34'],
                'id': 'n72',
                'magnetic_type': 'III',
                'node': 'n20',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/C4h-C2h#',
                'symbol': 'C_4h(C_2h)',
                'unitary': {'member': 0, 'node': 'n10'}
            },
            {
                'centralizer': 'n101',
                'class_size': 3,
                'covers': ['n17', 'n27', 'n31'],
                'id': 'n73',
                'magnetic_type': 'III',
                'node': 'n20',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/C4h-S4#',
                'symbol': 'C_4h(S_4)',
                'unitary': {'member': 0, 'node': 'n11'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n13', 'n35', 'n37'],
                'id': 'n74',
                'magnetic_type': 'III',
                'node': 'n21',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/C4v-C4#',
                'symbol': 'C_4v(C_4)',
                'unitary': {'member': 0, 'node': 'n07'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n18', 'n27', 'n37'],
                'id': 'n75',
                'magnetic_type': 'III',
                'node': 'n21',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/C4v-C2v#',
                'symbol': 'C_4v(C_2v)',
                'unitary': {'member': 0, 'node': 'n12'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n19', 'n27', 'n35'],
                'id': 'n76',
                'magnetic_type': 'III',
                'node': 'n21',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/C4v-C2v#',
                'symbol': 'C_4v(C_2v)',
                'unitary': {'member': 0, 'node': 'n13'}
            },
            {
                'centralizer': 'n103',
                'class_size': 1,
                'covers': ['n14', 'n31', 'n35'],
                'id': 'n77',
                'magnetic_type': 'III',
                'node': 'n22',
                'normal': True,
                'normalizer': 'n130',
                'order': 8,
                'record': 'magnetic/D2h-D2#',
                'symbol': 'D_2h(D_2)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n103',
                'class_size': 3,
                'covers': ['n16', 'n28', 'n32', 'n35', 'n36'],
                'id': 'n78',
                'magnetic_type': 'III',
                'node': 'n22',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'member': 0, 'node': 'n10'}
            },
            {
                'centralizer': 'n103',
                'class_size': 3,
                'covers': ['n18', 'n28', 'n31', 'n33', 'n36'],
                'id': 'n79',
                'magnetic_type': 'III',
                'node': 'n22',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/D2h-C2v#',
                'symbol': 'D_2h(C_2v)',
                'unitary': {'member': 0, 'node': 'n12'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n14', 'n34', 'n37'],
                'id': 'n80',
                'magnetic_type': 'III',
                'node': 'n23',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/D2d-D2#',
                'symbol': 'D_2d(D_2)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n17', 'n28', 'n37'],
                'id': 'n81',
                'magnetic_type': 'III',
                'node': 'n23',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/D2d-S4#',
                'symbol': 'D_2d(S_4)',
                'unitary': {'member': 0, 'node': 'n11'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n19', 'n28', 'n34'],
                'id': 'n82',
                'magnetic_type': 'III',
                'node': 'n23',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/D2d-C2v#',
                'symbol': 'D_2d(C_2v)',
                'unitary': {'member': 0, 'node': 'n13'}
            },
            {
                'centralizer': 'n105',
                'class_size': 3,
                'covers': ['n15', 'n31', 'n37', 'n39', 'n42'],
                'id': 'n83',
                'magnetic_type': 'III',
                'node': 'n24',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/D2h-D2#',
                'symbol': 'D_2h(D_2)',
                'unitary': {'member': 0, 'node': 'n09'}
            },
            {
                'centralizer': 'n105',
                'class_size': 3,
                'covers': ['n16', 'n29', 'n37', 'n40', 'n43'],
                'id': 'n84',
                'magnetic_type': 'III',
                'node': 'n24',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'member': 0, 'node': 'n10'}
            },
            {
                'centralizer': 'n105',
                'class_size': 3,
                'covers': ['n19', 'n29', 'n31', 'n41', 'n44'],
                'id': 'n85',
                'magnetic_type': 'III',
                'node': 'n24',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/D2h-C2v#',
                'symbol': 'D_2h(C_2v)',
                'unitary': {'member': 0, 'node': 'n13'}
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n20', 'n30', 'n32', 'n38', 'n40', 'n42', 'n44'],
                'id': 'n86',
                'magnetic_type': 'III',
                'node': 'n24',
                'normal': False,
                'normalizer': 'n105',
                'order': 8,
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'member': 3, 'node': 'n14'}
            },
            {
                'centralizer': 'n105',
                'class_size': 6,
                'covers': ['n21', 'n30', 'n33', 'n38', 'n39', 'n41', 'n43'],
                'id': 'n87',
                'magnetic_type': 'III',
                'node': 'n24',
                'normal': False,
                'normalizer': 'n105',
                'order': 8,
                'record': 'magnetic/D2h-C2v#',
                'symbol': 'D_2h(C_2v)',
                'unitary': {'member': 3, 'node': 'n15'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n15', 'n34', 'n35'],
                'id': 'n88',
                'magnetic_type': 'III',
                'node': 'n25',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/D2d-D2#',
                'symbol': 'D_2d(D_2)',
                'unitary': {'member': 0, 'node': 'n09'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n17', 'n29', 'n35'],
                'id': 'n89',
                'magnetic_type': 'III',
                'node': 'n25',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/D2d-S4#',
                'symbol': 'D_2d(S_4)',
                'unitary': {'member': 0, 'node': 'n11'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n18', 'n29', 'n34'],
                'id': 'n90',
                'magnetic_type': 'III',
                'node': 'n25',
                'normal': False,
                'normalizer': 'n122',
                'order': 8,
                'record': 'magnetic/D2d-C2v#',
                'symbol': 'D_2d(C_2v)',
                'unitary': {'member': 0, 'node': 'n12'}
            },
            {
                'centralizer': 'n24',
                'class_size': 1,
                'covers': ['n12', 'n14'],
                'id': 'n91',
                'magnetic_type': 'I',
                'node': 'n26',
                'normal': True,
                'normalizer': 'n130',
                'order': 12,
                'record': 'rotation/T#',
                'symbol': 'T'
            },
            {
                'centralizer': 'n24',
                'class_size': 4,
                'covers': ['n20', 'n45', 'n46', 'n47'],
                'id': 'n92',
                'magnetic_type': 'I',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n118',
                'order': 12,
                'record': 'rotation/D3d#',
                'symbol': 'D_3d'
            },
            {
                'centralizer': 'n24',
                'class_size': 4,
                'covers': ['n23', 'n45', 'n48', 'n49'],
                'id': 'n93',
                'magnetic_type': 'II',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n118',
                'order': 12,
                'record': 'magnetic/D3-1p#',
                'symbol': "D_31'"
            },
            {
                'centralizer': 'n94',
                'class_size': 4,
                'covers': ['n24', 'n46', 'n48', 'n50'],
                'id': 'n94',
                'magnetic_type': 'II',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n118',
                'order': 12,
                'record': 'magnetic/S6-1p#',
                'symbol': "S_61'"
            },
            {
                'centralizer': 'n24',
                'class_size': 4,
                'covers': ['n26', 'n47', 'n48', 'n51'],
                'id': 'n95',
                'magnetic_type': 'II',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n118',
                'order': 12,
                'record': 'magnetic/C3v-1p#',
                'symbol': "C_3v1'"
            },
            {
                'centralizer': 'n24',
                'class_size': 4,
                'covers': ['n39', 'n45', 'n50', 'n51'],
                'id': 'n96',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n118',
                'order': 12,
                'record': 'magnetic/D3d-D3#',
                'symbol': 'D_3d(D_3)',
                'unitary': {'member': 0, 'node': 'n16'}
            },
            {
                'centralizer': 'n24',
                'class_size': 4,
                'covers': ['n40', 'n46', 'n49', 'n51'],
                'id': 'n97',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n118',
                'order': 12,
                'record': 'magnetic/D3d-S6#',
                'symbol': 'D_3d(S_6)',
                'unitary': {'member': 0, 'node': 'n17'}
            },
            {
                'centralizer': 'n24',
                'class_size': 4,
                'covers': ['n41', 'n47', 'n49', 'n50'],
                'id': 'n98',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n118',
                'order': 12,
                'record': 'magnetic/D3d-C3v#',
                'symbol': 'D_3d(C_3v)',
                'unitary': {'member': 0, 'node': 'n18'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n52', 'n53', 'n54', 'n55', 'n56', 'n57', 'n58'],
                'id': 'n99',
                'magnetic_type': 'I',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n122',
                'order': 16,
                'record': 'rotation/D4h#',
                'symbol': 'D_4h'
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n52', 'n59', 'n60', 'n61', 'n68', 'n69', 'n70'],
                'id': 'n100',
                'magnetic_type': 'II',
                'node': 'n19',
                'normal': False,
                'normalizer': 'n122',
                'order': 16,
                'record': 'magnetic/D4-1p#',
                'symbol': "D_41'"
            },
            {
                'centralizer': 'n101',
                'class_size': 3,
                'covers': ['n53', 'n59', 'n62', 'n63', 'n71', 'n72', 'n73'],
                'id': 'n101',
                'magnetic_type': 'II',
                'node': 'n20',
                'normal': False,
                'normalizer': 'n122',
                'order': 16,
                'record': 'magnetic/C4h-1p#',
                'symbol': "C_4h1'"
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n54', 'n59', 'n64', 'n65', 'n74', 'n75', 'n76'],
                'id': 'n102',
                'magnetic_type': 'II',
                'node': 'n21',
                'normal': False,
                'normalizer': 'n122',
                'order': 16,
                'record': 'magnetic/C4v-1p#',
                'symbol': "C_4v1'"
            },
            {
                'centralizer': 'n103',
                'class_size': 1,
                'covers': ['n55', 'n60', 'n62', 'n64', 'n77', 'n78', 'n79'],
                'id': 'n103',
                'magnetic_type': 'II',
                'node': 'n22',
                'normal': True,
                'normalizer': 'n130',
                'order': 16,
                'record': 'magnetic/D2h-1p#',
                'symbol': "D_2h1'"
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n56', 'n60', 'n63', 'n65', 'n80', 'n81', 'n82'],
                'id': 'n104',
                'magnetic_type': 'II',
                'node': 'n23',
                'normal': False,
                'normalizer': 'n122',
                'order': 16,
                'record': 'magnetic/D2d-1p#',
                'symbol': "D_2d1'"
            },
            {
                'centralizer': 'n105',
                'class_size': 3,
                'covers': ['n57', 'n61', 'n62', 'n65', 'n66', 'n67', 'n83', 'n84', 'n85', 'n86', 'n87'],
                'id': 'n105',
                'magnetic_type': 'II',
                'node': 'n24',
                'normal': False,
                'normalizer': 'n122',
                'order': 16,
                'record': 'magnetic/D2h-1p#',
                'symbol': "D_2h1'"
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n58', 'n61', 'n63', 'n64', 'n88', 'n89', 'n90'],
                'id': 'n106',
                'magnetic_type': 'II',
                'node': 'n25',
                'normal': False,
                'normalizer': 'n122',
                'order': 16,
                'record': 'magnetic/D2d-1p#',
                'symbol': "D_2d1'"
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n52', 'n71', 'n74', 'n77', 'n80', 'n83', 'n88'],
                'id': 'n107',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n122',
                'order': 16,
                'record': 'magnetic/D4h-D4#',
                'symbol': 'D_4h(D_4)',
                'unitary': {'member': 0, 'node': 'n19'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n53', 'n68', 'n74', 'n78', 'n81', 'n84', 'n89'],
                'id': 'n108',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n122',
                'order': 16,
                'record': 'magnetic/D4h-C4h#',
                'symbol': 'D_4h(C_4h)',
                'unitary': {'member': 0, 'node': 'n20'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n54', 'n68', 'n71', 'n79', 'n82', 'n85', 'n90'],
                'id': 'n109',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n122',
                'order': 16,
                'record': 'magnetic/D4h-C4v#',
                'symbol': 'D_4h(C_4v)',
                'unitary': {'member': 0, 'node': 'n21'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n55', 'n69', 'n72', 'n75', 'n80', 'n84', 'n90'],
                'id': 'n110',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n122',
                'order': 16,
                'record': 'magnetic/D4h-D2h#',
                'symbol': 'D_4h(D_2h)',
                'unitary': {'member': 0, 'node': 'n22'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n56', 'n69', 'n73', 'n76', 'n77', 'n85', 'n89'],
                'id': 'n111',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n122',
                'order': 16,
                'record': 'magnetic/D4h-D2d#',
                'symbol': 'D_4h(D_2d)',
                'unitary': {'member': 0, 'node': 'n23'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n57', 'n70', 'n72', 'n76', 'n78', 'n82', 'n88'],
                'id': 'n112',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n122',
                'order': 16,
                'record': 'magnetic/D4h-D2h#',
                'symbol': 'D_4h(D_2h)',
                'unitary': {'member': 0, 'node': 'n24'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': ['n58', 'n70', 'n73', 'n75', 'n79', 'n81', 'n83'],
                'id': 'n113',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n122',
                'order': 16,
                'record': 'magnetic/D4h-D2d#',
                'symbol': 'D_4h(D_2d)',
                'unitary': {'member': 0, 'node': 'n25'}
            },
            {
                'centralizer': 'n24',
                'class_size': 1,
                'covers': ['n45', 'n52', 'n91'],
                'id': 'n114',
                'magnetic_type': 'I',
                'node': 'n29',
                'normal': True,
                'normalizer': 'n130',
                'order': 24,
                'record': 'rotation/O#',
                'symbol': 'O'
            },
            {
                'centralizer': 'n24',
                'class_size': 1,
                'covers': ['n46', 'n55', 'n91'],
                'id': 'n115',
                'magnetic_type': 'I',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n130',
                'order': 24,
                'record': 'rotation/Th#',
                'symbol': 'T_h'
            },
            {
                'centralizer': 'n24',
                'class_size': 1,
                'covers': ['n47', 'n56', 'n91'],
                'id': 'n116',
                'magnetic_type': 'I',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n130',
                'order': 24,
                'record': 'rotation/Td#',
                'symbol': 'T_d'
            },
            {
                'centralizer': 'n24',
                'class_size': 1,
                'covers': ['n48', 'n60', 'n91'],
                'id': 'n117',
                'magnetic_type': 'II',
                'node': 'n26',
                'normal': True,
                'normalizer': 'n130',
                'order': 24,
                'record': 'magnetic/T-1p#',
                'symbol': "T1'"
            },
            {
                'centralizer': 'n24',
                'class_size': 4,
                'covers': ['n66', 'n92', 'n93', 'n94', 'n95', 'n96', 'n97', 'n98'],
                'id': 'n118',
                'magnetic_type': 'II',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n118',
                'order': 24,
                'record': 'magnetic/D3d-1p#',
                'symbol': "D_3d1'"
            },
            {
                'centralizer': 'n24',
                'class_size': 1,
                'covers': ['n49', 'n69', 'n91'],
                'id': 'n119',
                'magnetic_type': 'III',
                'node': 'n29',
                'normal': True,
                'normalizer': 'n130',
                'order': 24,
                'record': 'magnetic/O-T#',
                'symbol': 'O(T)',
                'unitary': {'member': 0, 'node': 'n26'}
            },
            {
                'centralizer': 'n24',
                'class_size': 1,
                'covers': ['n50', 'n77', 'n91'],
                'id': 'n120',
                'magnetic_type': 'III',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n130',
                'order': 24,
                'record': 'magnetic/Th-T#',
                'symbol': 'T_h(T)',
                'unitary': {'member': 0, 'node': 'n26'}
            },
            {
                'centralizer': 'n24',
                'class_size': 1,
                'covers': ['n51', 'n80', 'n91'],
                'id': 'n121',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n130',
                'order': 24,
                'record': 'magnetic/Td-T#',
                'symbol': 'T_d(T)',
                'unitary': {'member': 0, 'node': 'n26'}
            },
            {
                'centralizer': 'n62',
                'class_size': 3,
                'covers': [
                    'n99',
                    'n100',
                    'n101',
                    'n102',
                    'n103',
                    'n104',
                    'n105',
                    'n106',
                    'n107',
                    'n108',
                    'n109',
                    'n110',
                    'n111',
                    'n112',
                    'n113'
                ],
                'id': 'n122',
                'magnetic_type': 'II',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n122',
                'order': 32,
                'record': 'magnetic/D4h-1p#',
                'symbol': "D_4h1'"
            },
            {
                'centralizer': 'n24',
                'class_size': 1,
                'covers': ['n92', 'n99', 'n114', 'n115', 'n116'],
                'id': 'n123',
                'magnetic_type': 'I',
                'node': 'n32',
                'normal': True,
                'normalizer': 'n130',
                'order': 48,
                'record': 'rotation/Oh#',
                'symbol': 'O_h'
            },
            {
                'centralizer': 'n24',
                'class_size': 1,
                'covers': ['n93', 'n100', 'n114', 'n117', 'n119'],
                'id': 'n124',
                'magnetic_type': 'II',
                'node': 'n29',
                'normal': True,
                'normalizer': 'n130',
                'order': 48,
                'record': 'magnetic/O-1p#',
                'symbol': "O1'"
            },
            {
                'centralizer': 'n24',
                'class_size': 1,
                'covers': ['n94', 'n103', 'n115', 'n117', 'n120'],
                'id': 'n125',
                'magnetic_type': 'II',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n130',
                'order': 48,
                'record': 'magnetic/Th-1p#',
                'symbol': "T_h1'"
            },
            {
                'centralizer': 'n24',
                'class_size': 1,
                'covers': ['n95', 'n104', 'n116', 'n117', 'n121'],
                'id': 'n126',
                'magnetic_type': 'II',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n130',
                'order': 48,
                'record': 'magnetic/Td-1p#',
                'symbol': "T_d1'"
            },
            {
                'centralizer': 'n24',
                'class_size': 1,
                'covers': ['n96', 'n107', 'n114', 'n120', 'n121'],
                'id': 'n127',
                'magnetic_type': 'III',
                'node': 'n32',
                'normal': True,
                'normalizer': 'n130',
                'order': 48,
                'record': 'magnetic/Oh-O#',
                'symbol': 'O_h(O)',
                'unitary': {'member': 0, 'node': 'n29'}
            },
            {
                'centralizer': 'n24',
                'class_size': 1,
                'covers': ['n97', 'n110', 'n115', 'n119', 'n121'],
                'id': 'n128',
                'magnetic_type': 'III',
                'node': 'n32',
                'normal': True,
                'normalizer': 'n130',
                'order': 48,
                'record': 'magnetic/Oh-Th#',
                'symbol': 'O_h(T_h)',
                'unitary': {'member': 0, 'node': 'n30'}
            },
            {
                'centralizer': 'n24',
                'class_size': 1,
                'covers': ['n98', 'n111', 'n116', 'n119', 'n120'],
                'id': 'n129',
                'magnetic_type': 'III',
                'node': 'n32',
                'normal': True,
                'normalizer': 'n130',
                'order': 48,
                'record': 'magnetic/Oh-Td#',
                'symbol': 'O_h(T_d)',
                'unitary': {'member': 0, 'node': 'n31'}
            },
            {
                'centralizer': 'n24',
                'class_size': 1,
                'covers': ['n118', 'n122', 'n123', 'n124', 'n125', 'n126', 'n127', 'n128', 'n129'],
                'id': 'n130',
                'magnetic_type': 'II',
                'node': 'n32',
                'normal': True,
                'normalizer': 'n130',
                'order': 96,
                'record': 'magnetic/Oh-1p#',
                'symbol': "O_h1'"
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
            'corepresentation': 'Eg',
            'symmetrized_cube': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'T1g', 'multiplicity': 1}],
            'corepresentation': 'T1g',
            'symmetrized_cube': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'T1g', 'multiplicity': 2},
                {'corepresentation': 'T2g', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'multiplicity': 1},
                {'corepresentation': 'T2g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'T1g', 'multiplicity': 1}],
            'corepresentation': 'T2g',
            'symmetrized_cube': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'T1g', 'multiplicity': 1},
                {'corepresentation': 'T2g', 'multiplicity': 2}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'multiplicity': 1},
                {'corepresentation': 'T2g', 'multiplicity': 1}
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
            'corepresentation': 'Eu',
            'symmetrized_cube': [
                {'corepresentation': 'A1u', 'multiplicity': 1},
                {'corepresentation': 'A2u', 'multiplicity': 1},
                {'corepresentation': 'Eu', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'T1g', 'multiplicity': 1}],
            'corepresentation': 'T1u',
            'symmetrized_cube': [
                {'corepresentation': 'A2u', 'multiplicity': 1},
                {'corepresentation': 'T1u', 'multiplicity': 2},
                {'corepresentation': 'T2u', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'multiplicity': 1},
                {'corepresentation': 'T2g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'T1g', 'multiplicity': 1}],
            'corepresentation': 'T2u',
            'symmetrized_cube': [
                {'corepresentation': 'A1u', 'multiplicity': 1},
                {'corepresentation': 'T1u', 'multiplicity': 1},
                {'corepresentation': 'T2u', 'multiplicity': 2}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'multiplicity': 1},
                {'corepresentation': 'T2g', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/Oh#/character_table/irreps',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 3, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 3, '3,1': 2},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 3, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 3, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1g',
            'series': {
                'axial_even': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1]},
                'polar_even': {'denominator': [2, 4, 6], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 4, 6], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 3, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 3, '3,1': 2},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 3, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 3, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A2g',
            'series': {
                'axial_even': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1]},
                'polar_even': {'denominator': [2, 4, 6], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 4, 6], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 0, '2,1': 0, '2,2': 7, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 5, '2,1': 1, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 1, '2,2': 7, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 1, '2,1': 0, '2,2': 7, '3,1': 1},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'Eg',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1, 0, 1, 1, 1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 9, '2,1': 3, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 12, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'T1g',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 4], 'numerator': [1, 1, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 9, '2,1': 3, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 12, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'T2g',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 4], 'numerator': [1, 1, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 3, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 3, '3,1': 2},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 3, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 3, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1u',
            'series': {
                'axial_even': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1]},
                'polar_even': {'denominator': [2, 4, 6], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 4, 6], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 3, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 3, '3,1': 2},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 3, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 3, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A2u',
            'series': {
                'axial_even': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1]},
                'polar_even': {'denominator': [2, 4, 6], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 4, 6], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 0, '2,1': 0, '2,2': 7, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 5, '2,1': 1, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 1, '2,2': 7, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 1, '2,1': 0, '2,2': 7, '3,1': 1},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'Eu',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1, 0, 1, 1, 1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 9, '2,1': 3, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 12, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'T1u',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 4], 'numerator': [1, 1, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 9, '2,1': 3, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 12, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'T2u',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 4], 'numerator': [1, 1, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 9, '2,1': 3, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 12, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 4], 'numerator': [1, 1, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 9, '1,3': 0, '2,1': 0, '2,2': 27, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 9, '1,3': 21, '2,1': 9, '2,2': 27, '3,1': 21},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 9, '2,2': 27, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 11, '2,1': 0, '2,2': 27, '3,1': 11},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [2, 1, 2, 2, 1, 2]},
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [2, 2, 2, 2, 3, 1, 2, 2, 3, 2, 2, 1, 1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [2, 0, 2, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [2, 0, 2, 0, 1]}
            }
        }
    ]
}
