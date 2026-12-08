# C8h-C4h (C_8h(C_4h)): data/json/C8h-C4h.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['Ag', 'Bg', '1E1g', 'Au', 'Bu', '1E1u'],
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
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': 'Bg',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E1g',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/2/couplings/0',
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
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': 'Bu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E1u',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': 'Bg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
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
                        'c': 'Ag',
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
                        'c': 'Ag',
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
                        'c': 'Ag',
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
                'a': 'Bg',
                'b': '1E1g',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1g',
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
                        'c': '1E1g',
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
                'a': 'Bg',
                'b': 'Au',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': 'Bu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Au',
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
                        'c': 'Au',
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
                        'c': 'Au',
                        'kappa': 3,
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
                        'c': 'Au',
                        'kappa': 4,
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
                'a': 'Bg',
                'b': '1E1u',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1u',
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
                        'c': '1E1u',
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
                'a': '1E1g',
                'b': '1E1g',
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
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': Rational(4,1),
                        'c': 'Ag',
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
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': 'Au',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': 'Bu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1u',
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
                'a': '1E1g',
                'b': '1E1u',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Au',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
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
                                    {'e': Rational(-1,1), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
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
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': 'Bu',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E1u',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': 'Bu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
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
                        'c': 'Ag',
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
                        'c': 'Ag',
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
                        'c': 'Ag',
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
                'a': 'Bu',
                'b': '1E1u',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1g',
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
                        'c': '1E1g',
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
                'a': '1E1u',
                'b': '1E1u',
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
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': Rational(4,1),
                        'c': 'Ag',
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
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/33/couplings/0',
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
                Rational(-2,1),
                Rational(2,1),
                Rational(2,1),
                Rational(2,1),
                Rational(-2,1)
            ],
            [
                Rational(2,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1)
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
                Rational(-2,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(-2,1),
                Rational(2,1)
            ],
            [
                Rational(2,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1)
            ]
        ],
        'classes': [['E'], ['C4', 'C43'], ['C2'], ['i'], ['sh'], ['S4', 'S43']],
        'rows': [['Ag'], ['Bg', 'Bg'], ['1E1g', '2E1g'], ['Au'], ['Bu', 'Bu'], ['1E1u', '2E1u']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'Ag'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'b',
            'indicator': -1,
            'irrep': 'Bg'
        },
        {'case': 'c', 'indicator': 0, 'irrep': '1E1g', 'partner': '2E1g'},
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'Au'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'b',
            'indicator': -1,
            'irrep': 'Bu'
        },
        {'case': 'c', 'indicator': 0, 'irrep': '1E1u', 'partner': '2E1u'}
    ],
    'frame': {
        'matrix': [
            [Rational(1,1), Rational(0,1), Rational(0,1)],
            [Rational(0,1), Rational(1,1), Rational(0,1)],
            [Rational(0,1), Rational(0,1), Rational(1,1)]
        ],
        'node': 'n08'
    },
    'fusion': {
        'corepresentations': ['Ag', 'Bg', '1E1g', 'Au', 'Bu', '1E1u'],
        'products': [
            {'a': 'Ag', 'b': 'Ag', 'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]},
            {'a': 'Ag', 'b': 'Bg', 'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]},
            {
                'a': 'Ag',
                'b': '1E1g',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {'a': 'Ag', 'b': 'Au', 'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]},
            {'a': 'Ag', 'b': 'Bu', 'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]},
            {
                'a': 'Ag',
                'b': '1E1u',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {'a': 'Bg', 'b': 'Bg', 'terms': [{'corepresentation': 'Ag', 'multiplicity': 4}]},
            {
                'a': 'Bg',
                'b': '1E1g',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 2}]
            },
            {'a': 'Bg', 'b': 'Au', 'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]},
            {'a': 'Bg', 'b': 'Bu', 'terms': [{'corepresentation': 'Au', 'multiplicity': 4}]},
            {
                'a': 'Bg',
                'b': '1E1u',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 2}]
            },
            {
                'a': '1E1g',
                'b': '1E1g',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 2},
                    {'corepresentation': 'Bg', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1g',
                'b': 'Au',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': 'Bu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 2}]
            },
            {
                'a': '1E1g',
                'b': '1E1u',
                'terms': [
                    {'corepresentation': 'Au', 'multiplicity': 2},
                    {'corepresentation': 'Bu', 'multiplicity': 1}
                ]
            },
            {'a': 'Au', 'b': 'Au', 'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]},
            {'a': 'Au', 'b': 'Bu', 'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]},
            {
                'a': 'Au',
                'b': '1E1u',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {'a': 'Bu', 'b': 'Bu', 'terms': [{'corepresentation': 'Ag', 'multiplicity': 4}]},
            {
                'a': 'Bu',
                'b': '1E1u',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 2}]
            },
            {
                'a': '1E1u',
                'b': '1E1u',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 2},
                    {'corepresentation': 'Bg', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/C8h#',
        'H': 'rotation/C4h#',
        'abstract_type': 'rotation/C8h#/group/abstract_type',
        'allowed_properties': [
            {
                'irrep': 'Bg',
                'jahn': 'aV4',
                'properties': ['the imaginary part of the third-order susceptibility'],
                'spaces': ['polar-2', 'axial-1', 'electrogyration', 'electrogyration', 'photoelastic']
            },
            {
                'irrep': 'Bg',
                'jahn': 'aV2[V2]',
                'properties': [
                    'the imaginary part of second-harmonic generation induced by an electric field'
                ],
                'spaces': ['electrogyration', 'photoelastic']
            },
            {
                'irrep': 'Bg',
                'jahn': 'aV[V3]',
                'properties': ['the imaginary part of third-harmonic generation'],
                'spaces': ['third-harmonic']
            }
        ],
        'antiunitary_character': 'Bg',
        'centralizer': {'normalizer_index': 2, 'symbol': "C_infh1'"},
        'gap_smallgroup_id': 'rotation/C8h#/group/gap_smallgroup_id',
        'hermann_mauguin': "8'/m",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/C8#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/S8#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/C8h#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/C8h#'
            }
        },
        'magnetic_type': 'III',
        'node': 'n08',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "D_infh1'"},
        'preimage': 'magnetic-double/2C8h-C4h#',
        'symbol': 'C_8h(C_4h)',
        'symmetry_number': 'rotation/C8h#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/C8h#/subduction_basis',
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
                'case': 'b',
                'complete': True,
                'corepresentation': 'Bg',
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
                'corepresentation': '1E1g',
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
                'case': 'a',
                'complete': True,
                'corepresentation': 'Au',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'b',
                'complete': True,
                'corepresentation': 'Bu',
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
                'corepresentation': '1E1u',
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
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/g/table/0/Ag'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/u/table/1/Ag'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/g/table/2/Ag'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/u/table/3/Ag'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/g/table/4/Ag'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/u/table/0/Ag'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/g/table/1/Ag'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/u/table/2/Ag'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/g/table/3/Ag'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/u/table/4/Ag'
            },
            {
                'J': 0,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/g/table/0/Bg'
            },
            {
                'J': 1,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/u/table/1/Bg'
            },
            {
                'J': 2,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/g/table/2/Bg'
            },
            {
                'J': 3,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/u/table/3/Bg'
            },
            {
                'J': 4,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/g/table/4/Bg'
            },
            {
                'J': 0,
                'kind': 'magnetic',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/u/table/0/Bg'
            },
            {
                'J': 1,
                'kind': 'magnetic',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/g/table/1/Bg'
            },
            {
                'J': 2,
                'kind': 'magnetic',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/u/table/2/Bg'
            },
            {
                'J': 3,
                'kind': 'magnetic',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/g/table/3/Bg'
            },
            {
                'J': 4,
                'kind': 'magnetic',
                'multiplicity': 'rotation/C8h#/subduction_o3/parities/u/table/4/Bg'
            }
        ],
        'rings': {
            'axial_even': 'rotation/C8#/invariants',
            'axial_odd': 'rotation/S8#/invariants',
            'polar_even': 'rotation/C8h#/invariants',
            'polar_odd': 'rotation/C8h#/invariants'
        },
        'two_vectors': {
            'counts': [
                {'a': 1, 'b': 1, 'count': 0},
                {'a': 1, 'b': 2, 'count': 0},
                {'a': 1, 'b': 3, 'count': 0},
                {'a': 1, 'b': 4, 'count': 0},
                {'a': 1, 'b': 5, 'count': 0},
                {'a': 2, 'b': 1, 'count': 0},
                {'a': 2, 'b': 2, 'count': 8},
                {'a': 2, 'b': 3, 'count': 4},
                {'a': 2, 'b': 4, 'count': 14},
                {'a': 3, 'b': 1, 'count': 0},
                {'a': 3, 'b': 2, 'count': 0},
                {'a': 3, 'b': 3, 'count': 0},
                {'a': 4, 'b': 1, 'count': 4},
                {'a': 4, 'b': 2, 'count': 14},
                {'a': 5, 'b': 1, 'count': 0}
            ],
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': [
                {'a': 1, 'b': 1, 'basis': []},
                {'a': 1, 'b': 2, 'basis': []},
                {'a': 1, 'b': 3, 'basis': []},
                {'a': 2, 'b': 1, 'basis': []},
                'rotation/C8h#/invariants/vector_pairs/1/polynomials/4',
                {'a': 3, 'b': 1, 'basis': []}
            ]
        },
        'vector_pairs': [
            {
                'counts': 'rotation/C8h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/C8h#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 2},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 8},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 8},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 14},
                    {'a': 3, 'b': 1, 'count': 2},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 10},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 14},
                    {'a': 5, 'b': 1, 'count': 8}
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
                            },
                            {
                                '0,1,0;1,2,0': Rational(-3,1),
                                '0,1,0;3,0,0': Rational(1,1),
                                '1,0,0;0,3,0': Rational(-1,1),
                                '1,0,0;2,1,0': Rational(3,1)
                            }
                        ]
                    },
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/C8h#/invariants/vector_pairs/0/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {
                                '0,3,0;0,1,0': Rational(1,1),
                                '1,2,0;1,0,0': Rational(-3,1),
                                '2,1,0;0,1,0': Rational(-3,1),
                                '3,0,0;1,0,0': Rational(1,1)
                            },
                            {
                                '0,3,0;1,0,0': Rational(-1,1),
                                '1,2,0;0,1,0': Rational(-3,1),
                                '2,1,0;1,0,0': Rational(3,1),
                                '3,0,0;0,1,0': Rational(1,1)
                            }
                        ]
                    }
                ]
            },
            {
                'counts': 'rotation/C8h#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/C8h#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/C8h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/C8h#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/C8h#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/C8h#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 8},
                    {'a': 2, 'b': 3, 'count': 4},
                    {'a': 2, 'b': 4, 'count': 14},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 4},
                    {'a': 4, 'b': 2, 'count': 14},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {'a': 1, 'b': 2, 'basis': []},
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/C8h#/invariants/vector_pairs/1/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/C8h#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/C8h#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 4},
                    {'a': 1, 'b': 3, 'count': 2},
                    {'a': 1, 'b': 4, 'count': 7},
                    {'a': 1, 'b': 5, 'count': 8},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 8},
                    {'a': 2, 'b': 3, 'count': 4},
                    {'a': 2, 'b': 4, 'count': 14},
                    {'a': 3, 'b': 1, 'count': 2},
                    {'a': 3, 'b': 2, 'count': 10},
                    {'a': 3, 'b': 3, 'count': 10},
                    {'a': 4, 'b': 1, 'count': 4},
                    {'a': 4, 'b': 2, 'count': 14},
                    {'a': 5, 'b': 1, 'count': 8}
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
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {
                                '0,1,0;0,3,0': Rational(1,1),
                                '0,1,0;2,1,0': Rational(-3,1),
                                '1,0,0;1,2,0': Rational(-3,1),
                                '1,0,0;3,0,0': Rational(1,1)
                            },
                            {
                                '0,1,0;1,2,0': Rational(-3,1),
                                '0,1,0;3,0,0': Rational(1,1),
                                '1,0,0;0,3,0': Rational(-1,1),
                                '1,0,0;2,1,0': Rational(3,1)
                            }
                        ]
                    },
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/C8h#/invariants/vector_pairs/2/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {
                                '0,3,0;0,1,0': Rational(1,1),
                                '1,2,0;1,0,0': Rational(-3,1),
                                '2,1,0;0,1,0': Rational(-3,1),
                                '3,0,0;1,0,0': Rational(1,1)
                            },
                            {
                                '0,3,0;1,0,0': Rational(-1,1),
                                '1,2,0;0,1,0': Rational(-3,1),
                                '2,1,0;1,0,0': Rational(3,1),
                                '3,0,0;0,1,0': Rational(1,1)
                            }
                        ]
                    }
                ]
            },
            {
                'counts': 'rotation/S8#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/S8#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/C8h-C4h.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'Ag',
                'operators': {'terms': [{'irrep': 'Ag', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 2]}
                }
            },
            {
                'case': 'b',
                'dimension': 2,
                'kramers': True,
                'level': 'Bg',
                'operators': {
                    'terms': [{'irrep': 'Ag', 'multiplicity': 1}, {'irrep': 'Bg', 'multiplicity': 3}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 4, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 7]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 3, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [3, 0, 3, 0, 5]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1, 0, 0, 0, 6, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 1, 0, 0, 0, 6, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 3, 0, 0, 0, 2, 0, 0, 0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [3, 0, 0, 0, 2, 0, 0, 0, 3]}
                }
            },
            {
                'blocks': ['1E1g', '2E1g'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1E1g',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': 'Bg', 'multiplicity': 1},
                        {'irrep': '1E2g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 2, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [2], 'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 3, 0, 5]},
                    'electric-toroidal': {'count': [0, 1, 0, 3, 0]},
                    'magnetic': {'count': [0, 1, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 0, 5]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [1, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'Au',
                'operators': {'terms': [{'irrep': 'Ag', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 2]}
                }
            },
            {
                'case': 'b',
                'dimension': 2,
                'kramers': True,
                'level': 'Bu',
                'operators': {
                    'terms': [{'irrep': 'Ag', 'multiplicity': 1}, {'irrep': 'Bg', 'multiplicity': 3}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 4, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 7]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 3, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [3, 0, 3, 0, 5]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1, 0, 0, 0, 6, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 1, 0, 0, 0, 6, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 3, 0, 0, 0, 2, 0, 0, 0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [3, 0, 0, 0, 2, 0, 0, 0, 3]}
                }
            },
            {
                'blocks': ['1E1u', '2E1u'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1E1u',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': 'Bg', 'multiplicity': 1},
                        {'irrep': '1E2g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 2, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [2], 'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 3, 0, 5]},
                    'electric-toroidal': {'count': [0, 1, 0, 3, 0]},
                    'magnetic': {'count': [0, 1, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 0, 5]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [1, 0, 1]}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 2},
                        {'irrep': 'Bg', 'multiplicity': 1},
                        {'irrep': '1E1g', 'multiplicity': 1},
                        {'irrep': '1E2g', 'multiplicity': 1},
                        {'irrep': '1E3g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 0, 6, 0, 10]},
                    'electric-toroidal': {'count': [0, 4, 0, 8, 0]},
                    'magnetic': {'count': [0, 3, 0, 7, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 5, 0, 11]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [2, 0, 4, 0, 4, 0, 4, 0, 4]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 4, 0, 4, 0, 4, 0, 4, 0, 2]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 3, 0, 4, 0, 6, 0, 4, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [1, 0, 4, 0, 6, 0, 4, 0, 3]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 3},
                        {'irrep': 'Bg', 'multiplicity': 4},
                        {'irrep': '1E1g', 'multiplicity': 3},
                        {'irrep': '1E2g', 'multiplicity': 3},
                        {'irrep': '1E3g', 'multiplicity': 3}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 10,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [3, 0, 15, 0, 29]},
                    'electric-toroidal': {'count': [0, 9, 0, 21, 0]},
                    'magnetic': {'count': [0, 10, 0, 22, 0]},
                    'magnetic-toroidal': {'count': [4, 0, 16, 0, 28]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [3, 0, 12, 0, 14, 0, 12, 0, 9]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 9, 0, 12, 0, 14, 0, 12, 0, 3]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 10, 0, 12, 0, 12, 0, 12, 0, 4]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [4, 0, 12, 0, 12, 0, 12, 0, 10]}
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': 'Bg',
            'terms': [{'irrep': 'Ag', 'multiplicity': 1}, {'irrep': 'Bg', 'multiplicity': 3}]
        },
        {
            'corepresentation': '1E1g',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'irrep': 'Bg', 'multiplicity': 1},
                {'irrep': '1E2g', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': 'Bu',
            'terms': [{'irrep': 'Ag', 'multiplicity': 1}, {'irrep': 'Bg', 'multiplicity': 3}]
        },
        {
            'corepresentation': '1E1u',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'irrep': 'Bg', 'multiplicity': 1},
                {'irrep': '1E2g', 'multiplicity': 1}
            ]
        }
    ],
    'orbifold': {
        'G': 'rotation/C8h#/orbifold',
        'H': 'rotation/C4h#/orbifold',
        'images': {
            'axial_even': 'rotation/C8#/orbifold',
            'axial_odd': 'rotation/S8#/orbifold',
            'polar_even': 'rotation/C8h#/orbifold',
            'polar_odd': 'rotation/C8h#/orbifold'
        }
    },
    'permutation_representations': 'rotation/C8h#/permutation_representations',
    'representative': 1,
    'schema': 'point-group-atlas/magnetic/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'C8', 'elements': [1], 'sign': -1},
        {'class': 'C4', 'elements': [2], 'sign': 1},
        {'class': 'C83', 'elements': [3], 'sign': -1},
        {'class': 'C2', 'elements': [4], 'sign': 1},
        {'class': 'C85', 'elements': [5], 'sign': -1},
        {'class': 'C43', 'elements': [6], 'sign': 1},
        {'class': 'C87', 'elements': [7], 'sign': -1},
        {'class': 'i', 'elements': [8], 'sign': 1},
        {'class': 'sh', 'elements': [9], 'sign': 1},
        {'class': 'S8', 'elements': [10], 'sign': -1},
        {'class': 'S4', 'elements': [11], 'sign': 1},
        {'class': 'S83', 'elements': [12], 'sign': -1},
        {'class': 'S85', 'elements': [13], 'sign': -1},
        {'class': 'S43', 'elements': [14], 'sign': 1},
        {'class': 'S87', 'elements': [15], 'sign': -1}
    ],
    'splitting': [
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Ag',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'Ag',
            'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Ag',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'Bg',
            'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1g',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E1g',
            'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Bg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E2g',
            'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1g',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': '1E3g',
            'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Au',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'Au',
            'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Au',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'Bu',
            'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1u',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E1u',
            'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Bu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E2u',
            'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1u',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': '1E3u',
            'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': '1E1u',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'corepresentation': 'Bg',
                    'dim': 2,
                    'from': {'irrep': '1E2g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': '1E1g',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'corepresentation': 'Bu',
                    'dim': 2,
                    'from': {'irrep': '1E2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': '1E1u',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': '1E1u',
                    'dim': 2,
                    'from': {'irrep': '1E3u', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'm': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 1},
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 2},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'Bg',
                    'dim': 2,
                    'from': {'irrep': '1E2g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '1E1g',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '1E1g',
                    'dim': 2,
                    'from': {'irrep': '1E3g', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'm': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 1},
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
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 2},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Bu',
                    'dim': 2,
                    'from': {'irrep': '1E2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '1E1u',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '1E1u',
                    'dim': 2,
                    'from': {'irrep': '1E3u', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'm': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '1E1u',
                    'dim': 2,
                    'from': {'irrep': '1E3u', 'kappa': 2},
                    'kappa': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'm': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 1},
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 2},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Bg',
                    'dim': 2,
                    'from': {'irrep': '1E2g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Bg',
                    'dim': 2,
                    'from': {'irrep': '1E2g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '1E1g',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '1E1g',
                    'dim': 2,
                    'from': {'irrep': '1E3g', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'm': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '1E1g',
                    'dim': 2,
                    'from': {'irrep': '1E3g', 'kappa': 2},
                    'kappa': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'm': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 1},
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
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 2},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Bu',
                    'dim': 2,
                    'from': {'irrep': '1E2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Bu',
                    'dim': 2,
                    'from': {'irrep': '1E2u', 'kappa': 2},
                    'kappa': 2,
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
                    'corepresentation': '1E1u',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E1u',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E1u',
                    'dim': 2,
                    'from': {'irrep': '1E3u', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'm': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E1u',
                    'dim': 2,
                    'from': {'irrep': '1E3u', 'kappa': 2},
                    'kappa': 4,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'm': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 2},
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 3},
                    'kappa': 3,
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 1},
                    'kappa': 4,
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Bg',
                    'dim': 2,
                    'from': {'irrep': '1E2g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Bg',
                    'dim': 2,
                    'from': {'irrep': '1E2g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E1g',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E1g',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E1g',
                    'dim': 2,
                    'from': {'irrep': '1E3g', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'm': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E1g',
                    'dim': 2,
                    'from': {'irrep': '1E3g', 'kappa': 2},
                    'kappa': 4,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'm': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 2},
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
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 3},
                    'kappa': 3,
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
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 1},
                    'kappa': 4,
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
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Bu',
                    'dim': 2,
                    'from': {'irrep': '1E2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Bu',
                    'dim': 2,
                    'from': {'irrep': '1E2u', 'kappa': 2},
                    'kappa': 2,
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
                    'corepresentation': '1E1u',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E1u',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E1u',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E1u',
                    'dim': 2,
                    'from': {'irrep': '1E3u', 'kappa': 1},
                    'kappa': 4,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'm': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E1u',
                    'dim': 2,
                    'from': {'irrep': '1E3u', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'm': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 2},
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 3},
                    'kappa': 3,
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 1},
                    'kappa': 4,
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Bg',
                    'dim': 2,
                    'from': {'irrep': '1E2g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Bg',
                    'dim': 2,
                    'from': {'irrep': '1E2g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Bg',
                    'dim': 2,
                    'from': {'irrep': '1E2g', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 10}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -10}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E1g',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': -1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E1g',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -7}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E1g',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 9}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'm': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E1g',
                    'dim': 2,
                    'from': {'irrep': '1E3g', 'kappa': 1},
                    'kappa': 4,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'm': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E1g',
                    'dim': 2,
                    'from': {'irrep': '1E3g', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'm': -5}],
                            'mu': 2
                        }
                    ]
                }
            ],
            'vector_count': 121
        },
        'from': 'rotation/C8h#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {'1E1g': 0, '1E1u': 0, 'Ag': 1, 'Au': 0, 'Bg': 0, 'Bu': 0},
            {'1E1g': 1, '1E1u': 0, 'Ag': 1, 'Au': 0, 'Bg': 0, 'Bu': 0},
            {'1E1g': 1, '1E1u': 0, 'Ag': 1, 'Au': 0, 'Bg': 1, 'Bu': 0},
            {'1E1g': 2, '1E1u': 0, 'Ag': 1, 'Au': 0, 'Bg': 1, 'Bu': 0},
            {'1E1g': 2, '1E1u': 0, 'Ag': 3, 'Au': 0, 'Bg': 1, 'Bu': 0},
            {'1E1g': 3, '1E1u': 0, 'Ag': 3, 'Au': 0, 'Bg': 1, 'Bu': 0},
            {'1E1g': 3, '1E1u': 0, 'Ag': 3, 'Au': 0, 'Bg': 2, 'Bu': 0}
        ],
        'u': [
            {'1E1g': 0, '1E1u': 0, 'Ag': 0, 'Au': 1, 'Bg': 0, 'Bu': 0},
            {'1E1g': 0, '1E1u': 1, 'Ag': 0, 'Au': 1, 'Bg': 0, 'Bu': 0},
            {'1E1g': 0, '1E1u': 1, 'Ag': 0, 'Au': 1, 'Bg': 0, 'Bu': 1},
            {'1E1g': 0, '1E1u': 2, 'Ag': 0, 'Au': 1, 'Bg': 0, 'Bu': 1},
            {'1E1g': 0, '1E1u': 2, 'Ag': 0, 'Au': 3, 'Bg': 0, 'Bu': 1},
            {'1E1g': 0, '1E1u': 3, 'Ag': 0, 'Au': 3, 'Bg': 0, 'Bu': 1},
            {'1E1g': 0, '1E1u': 3, 'Ag': 0, 'Au': 3, 'Bg': 0, 'Bu': 2}
        ]
    },
    'subduction_o3': 'rotation/C4h#/subduction_o3',
    'subgroup_lattice': {
        'lattice': 'rotation/C8h#/subgroup_lattice',
        'nodes': [
            {'magnetic_type': 'I', 'node': 'n00', 'record': 'rotation/C1#', 'symbol': 'C_1'},
            {'magnetic_type': 'I', 'node': 'n01', 'record': 'rotation/C2#', 'symbol': 'C_2'},
            {'magnetic_type': 'I', 'node': 'n02', 'record': 'rotation/S2#', 'symbol': 'S_2'},
            {'magnetic_type': 'I', 'node': 'n03', 'record': 'rotation/C1v#', 'symbol': 'C_1v'},
            {'magnetic_type': 'I', 'node': 'n04', 'record': 'rotation/C4#', 'symbol': 'C_4'},
            {'magnetic_type': 'I', 'node': 'n05', 'record': 'rotation/C2h#', 'symbol': 'C_2h'},
            {'magnetic_type': 'I', 'node': 'n06', 'record': 'rotation/S4#', 'symbol': 'S_4'},
            {
                'magnetic_type': 'III',
                'node': 'n07',
                'record': 'magnetic/C8-C4#',
                'symbol': 'C_8(C_4)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {'magnetic_type': 'I', 'node': 'n08', 'record': 'rotation/C4h#', 'symbol': 'C_4h'},
            {
                'magnetic_type': 'III',
                'node': 'n09',
                'record': 'magnetic/S8-C4#',
                'symbol': 'S_8(C_4)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n10',
                'record': 'magnetic/C8h-C4h#',
                'symbol': 'C_8h(C_4h)',
                'unitary': {'member': 0, 'node': 'n08'}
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
            'corepresentation': 'Bg',
            'symmetrized_cube': [{'corepresentation': 'Bg', 'multiplicity': 2}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 3}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': '1E1g',
            'symmetrized_cube': [{'corepresentation': '1E1g', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': 'Bg', 'multiplicity': 1}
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
            'corepresentation': 'Bu',
            'symmetrized_cube': [{'corepresentation': 'Bu', 'multiplicity': 2}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 3}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': '1E1u',
            'symmetrized_cube': [{'corepresentation': '1E1u', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': 'Bg', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/C4h#/character_table/irreps',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 8, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'Ag',
            'series': {
                'axial_even': {'denominator': [1, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 2, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 12, '1,3': 0, '2,1': 0, '2,2': 14, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 12, '2,1': 12, '2,2': 14, '3,1': 12},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 12, '2,2': 14, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 9, '1,2': 0, '1,3': 20, '2,1': 0, '2,2': 14, '3,1': 20},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'Bg',
            'series': {
                'axial_even': {'denominator': [1, 2, 8], 'numerator': [1, 0, 0, 0, 6, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1, 3, 0, 0, 6, 2, 0, 0, 1, 3]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 6, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 6, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 8, '1,3': 0, '2,1': 0, '2,2': 20, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 8, '1,3': 16, '2,1': 8, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 8, '2,2': 20, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 0, '1,3': 16, '2,1': 0, '2,2': 20, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1g',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 8, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'Au',
            'series': {
                'axial_even': {'denominator': [1, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 2, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 12, '1,3': 0, '2,1': 0, '2,2': 14, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 12, '2,1': 12, '2,2': 14, '3,1': 12},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 12, '2,2': 14, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 9, '1,2': 0, '1,3': 20, '2,1': 0, '2,2': 14, '3,1': 20},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'Bu',
            'series': {
                'axial_even': {'denominator': [1, 2, 8], 'numerator': [1, 0, 0, 0, 6, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1, 3, 0, 0, 6, 2, 0, 0, 1, 3]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 6, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 6, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 8, '1,3': 0, '2,1': 0, '2,2': 20, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 8, '1,3': 16, '2,1': 8, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 8, '2,2': 20, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 0, '1,3': 16, '2,1': 0, '2,2': 20, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1u',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 18, '1,3': 0, '2,1': 0, '2,2': 44, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 18, '1,3': 36, '2,1': 18, '2,2': 44, '3,1': 36},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 18, '2,2': 44, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 9, '1,2': 0, '1,3': 32, '2,1': 0, '2,2': 44, '3,1': 32},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [1, 2, 8], 'numerator': [2, 2, 2, 2, 2, 2, 2, 2, 2]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [2, 1, 3, 1, 3, 3, 1, 3, 1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [2, 0, 4, 0, 4, 0, 4, 0, 4]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [2, 0, 4, 0, 4, 0, 4, 0, 4]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 58, '1,3': 0, '2,1': 0, '2,2': 110, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 27, '1,2': 58, '1,3': 92, '2,1': 58, '2,2': 110, '3,1': 92},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 58, '2,2': 110, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 30, '1,2': 0, '1,3': 96, '2,1': 0, '2,2': 110, '3,1': 96},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 8], 'numerator': [3, 6, 6, 6, 8, 6, 6, 6, 3]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [3, 7, 5, 7, 7, 5, 7, 5, 4]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [3, 0, 12, 0, 14, 0, 12, 0, 9]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [3, 0, 12, 0, 14, 0, 12, 0, 9]}
            }
        }
    ]
}
