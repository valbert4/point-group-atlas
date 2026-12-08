# 2Cinfh-1p (2C_infh1'): data/json/2Cinfh-1p.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_components': [
        {
            'component': 'Cphi',
            'inverse': {'component': 'Cphi', 't_multiplier': -1, 't_offset': [1, 1]},
            'square': {'component': 'Cphi', 't_multiplier': 2, 't_offset': [1, 1]}
        },
        {
            'component': 'iCphi',
            'inverse': {'component': 'iCphi', 't_multiplier': -1, 't_offset': [1, 1]},
            'square': {'component': 'Cphi', 't_multiplier': 2, 't_offset': [1, 1]}
        }
    ],
    'class_space': 'double/2Cinfh#/character_functions/class_space',
    'clebsch_gordan': {
        'corepresentations': ['Ag', '1Eg', 'Au', '1Eu', '1Ehg', '1Ehu'],
        'group': "2C_infh1'",
        'kind': 'family-law',
        'products': [
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehg', 'index': 'n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehu', 'index': 'n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehu', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehu', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehu', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehu', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Au'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehu', 'index': 'n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Au'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehg', 'index': 'n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehu', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehu', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehu', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehu', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': {'corepresentation': 'Ag'},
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
                        'c': {'corepresentation': 'Ag'},
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': '2n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eu', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eu', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': {'corepresentation': 'Au'},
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
                        'c': {'corepresentation': 'Au'},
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
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eu', 'index': '2n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eu', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eu', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehu', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehu', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': {'corepresentation': 'Ag'},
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
                        'c': {'corepresentation': 'Ag'},
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': '2n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehu', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            }
        ],
        'rules': [
            "e1, e2 and f1, f2: the bases of the two factors in the stored form (the rotation-diagonal basis of volume I's section 9 for a vector family, the kets of volume II's section 26.1 for a spinor family of its section 29.2, or the two irreps of a pair), the kinds of the factors named after the product (a vector and a spinor factor, or two spinor factors); |1>, |2>: the partners of the result, C = E/sqrt(N) (section 38)",
            'every block satisfies (D1(h) (x) D2(h)) C = C D(h) for h in 2H and (U1 (x) U2) C = C* U for the representative, U = N in case (a) and ((0, D(a^2)), (1, 0)) on the two irreps of a pair in case (c), D(a^2) = -1 on a spinor pair and +1 on a vector pair; its rows and coefficients are the same at every index pair of its condition',
            'the rule of section 38: in a square the exchange-symmetric copies first, then the antisymmetric ones; otherwise row order; at multiplicity 1 the first nonzero entry of column 1 has a positive real part or is i times a positive number (case a), or is positive (case c)',
            'A_g (x) 1E_n,g 2E_n,g, a vector and a spinor factor: 1E_n,g 2E_n,g |1> = e1 f1, |2> = e1 f2',
            'A_g (x) 1E_n,u 2E_n,u, a vector and a spinor factor: 1E_n,u 2E_n,u |1> = e1 f1, |2> = e1 f2',
            '1E_mg 2E_mg (x) 1E_n,g 2E_n,g, a vector and a spinor factor, m > n: 1E_(m-n),g 2E_(m-n),g |1> = e1 f2, |2> = -e2 f1; 1E_(m+n),g 2E_(m+n),g |1> = e1 f1, |2> = e2 f2',
            '1E_mg 2E_mg (x) 1E_n,g 2E_n,g, a vector and a spinor factor, m < n: 1E_(n-m),g 2E_(n-m),g |1> = e2 f1, |2> = e1 f2; 1E_(m+n),g 2E_(m+n),g |1> = e1 f1, |2> = e2 f2',
            '1E_mg 2E_mg (x) 1E_n,u 2E_n,u, a vector and a spinor factor, m > n: 1E_(m-n),u 2E_(m-n),u |1> = e1 f2, |2> = -e2 f1; 1E_(m+n),u 2E_(m+n),u |1> = e1 f1, |2> = e2 f2',
            '1E_mg 2E_mg (x) 1E_n,u 2E_n,u, a vector and a spinor factor, m < n: 1E_(n-m),u 2E_(n-m),u |1> = e2 f1, |2> = e1 f2; 1E_(m+n),u 2E_(m+n),u |1> = e1 f1, |2> = e2 f2',
            'A_u (x) 1E_n,g 2E_n,g, a vector and a spinor factor: 1E_n,u 2E_n,u |1> = e1 f1, |2> = e1 f2',
            'A_u (x) 1E_n,u 2E_n,u, a vector and a spinor factor: 1E_n,g 2E_n,g |1> = e1 f1, |2> = e1 f2',
            '1E_mu 2E_mu (x) 1E_n,g 2E_n,g, a vector and a spinor factor, m > n: 1E_(m-n),u 2E_(m-n),u |1> = e1 f2, |2> = -e2 f1; 1E_(m+n),u 2E_(m+n),u |1> = e1 f1, |2> = e2 f2',
            '1E_mu 2E_mu (x) 1E_n,g 2E_n,g, a vector and a spinor factor, m < n: 1E_(n-m),u 2E_(n-m),u |1> = e2 f1, |2> = e1 f2; 1E_(m+n),u 2E_(m+n),u |1> = e1 f1, |2> = e2 f2',
            '1E_mu 2E_mu (x) 1E_n,u 2E_n,u, a vector and a spinor factor, m > n: 1E_(m-n),g 2E_(m-n),g |1> = e1 f2, |2> = -e2 f1; 1E_(m+n),g 2E_(m+n),g |1> = e1 f1, |2> = e2 f2',
            '1E_mu 2E_mu (x) 1E_n,u 2E_n,u, a vector and a spinor factor, m < n: 1E_(n-m),g 2E_(n-m),g |1> = e2 f1, |2> = e1 f2; 1E_(m+n),g 2E_(m+n),g |1> = e1 f1, |2> = e2 f2',
            '1E_m,g 2E_m,g (x) 1E_n,g 2E_n,g, two spinor factors, m > n: 1E_(m-n)g 2E_(m-n)g |1> = e1 f2, |2> = -e2 f1; 1E_(m+n)g 2E_(m+n)g |1> = e1 f1, |2> = e2 f2',
            '1E_m,g 2E_m,g (x) 1E_n,g 2E_n,g, two spinor factors, m == n: A_g (kappa 1, exchange-symmetric) |1> = (i e1 f2 + i e2 f1)/sqrt2; A_g (kappa 2, exchange-antisymmetric) |1> = (e1 f2 - e2 f1)/sqrt2; 1E_2ng 2E_2ng |1> = e1 f1, |2> = e2 f2',
            '1E_m,g 2E_m,g (x) 1E_n,g 2E_n,g, two spinor factors, m < n: 1E_(n-m)g 2E_(n-m)g |1> = e2 f1, |2> = -e1 f2; 1E_(m+n)g 2E_(m+n)g |1> = e1 f1, |2> = e2 f2',
            '1E_m,g 2E_m,g (x) 1E_n,u 2E_n,u, two spinor factors, m > n: 1E_(m-n)u 2E_(m-n)u |1> = e1 f2, |2> = -e2 f1; 1E_(m+n)u 2E_(m+n)u |1> = e1 f1, |2> = e2 f2',
            '1E_m,g 2E_m,g (x) 1E_n,u 2E_n,u, two spinor factors, m == n: A_u (kappa 1, row order) |1> = (e1 f2 - e2 f1)/sqrt2; A_u (kappa 2, row order) |1> = (i e1 f2 + i e2 f1)/sqrt2; 1E_2nu 2E_2nu |1> = e1 f1, |2> = e2 f2',
            '1E_m,g 2E_m,g (x) 1E_n,u 2E_n,u, two spinor factors, m < n: 1E_(n-m)u 2E_(n-m)u |1> = e2 f1, |2> = -e1 f2; 1E_(m+n)u 2E_(m+n)u |1> = e1 f1, |2> = e2 f2',
            '1E_m,u 2E_m,u (x) 1E_n,u 2E_n,u, two spinor factors, m > n: 1E_(m-n)g 2E_(m-n)g |1> = e1 f2, |2> = -e2 f1; 1E_(m+n)g 2E_(m+n)g |1> = e1 f1, |2> = e2 f2',
            '1E_m,u 2E_m,u (x) 1E_n,u 2E_n,u, two spinor factors, m == n: A_g (kappa 1, exchange-symmetric) |1> = (i e1 f2 + i e2 f1)/sqrt2; A_g (kappa 2, exchange-antisymmetric) |1> = (e1 f2 - e2 f1)/sqrt2; 1E_2ng 2E_2ng |1> = e1 f1, |2> = e2 f2',
            '1E_m,u 2E_m,u (x) 1E_n,u 2E_n,u, two spinor factors, m < n: 1E_(n-m)g 2E_(n-m)g |1> = e2 f1, |2> = -e1 f2; 1E_(m+n)g 2E_(m+n)g |1> = e1 f1, |2> = e2 f2'
        ]
    },
    'corepresentation_table': {
        'characters': [
            {
                'Cphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(2,1),
                            'harmonic': {'coefficient': 2, 'constant': 0, 'index_symbol': 'n'},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'psi'
                },
                'iCphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(2,1),
                            'harmonic': {'coefficient': 2, 'constant': 0, 'index_symbol': 'n'},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'psi'
                }
            },
            {
                'Cphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(2,1),
                            'harmonic': {'coefficient': 2, 'constant': 0, 'index_symbol': 'n'},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'psi'
                },
                'iCphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(-2,1),
                            'harmonic': {'coefficient': 2, 'constant': 0, 'index_symbol': 'n'},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'psi'
                }
            }
        ],
        'classes': [
            {'component': 'Cphi', 't0': [0, 1], 't1': [1, 1]},
            {'component': 'iCphi', 't0': [0, 1], 't1': [1, 1]}
        ],
        'rows': [['1Ehg', '2Ehg'], ['1Ehu', '2Ehu']]
    },
    'corepresentations': [
        {'case': 'c', 'family': '1Ehg', 'index': 'n', 'partner': '2Ehg'},
        {'case': 'c', 'family': '1Ehu', 'index': 'n', 'partner': '2Ehu'}
    ],
    'domain': 'continuous',
    'fusion': {
        'condition_grammar': ['always', 'm == n', 'm != n', 'm > n', 'm < n'],
        'corepresentations': ['Ag', '1Eg', 'Au', '1Eu', '1Ehg', '1Ehu'],
        'index_grammar': ['m', 'n', 'm+n', 'm-n', 'n-m', '|m-n|', '2n'],
        'index_symbols': {'a': 'm', 'b': 'n', 'square': 'n'},
        'kind': 'family-law',
        'rules': [
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Ehg', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Ehu', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [
                    {'corepresentation': '1Ehg', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': '1Ehg', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [
                    {'corepresentation': '1Ehu', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': '1Ehu', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': 'Au'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Ehu', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'Au'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Ehg', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [
                    {'corepresentation': '1Ehu', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': '1Ehu', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [
                    {'corepresentation': '1Ehg', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': '1Ehg', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'm != n',
                'terms': [
                    {'corepresentation': '1Eg', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': '1Eg', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'm == n',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 2},
                    {'corepresentation': '1Eg', 'index': '2n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm != n',
                'terms': [
                    {'corepresentation': '1Eu', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': '1Eu', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm == n',
                'terms': [
                    {'corepresentation': 'Au', 'multiplicity': 2},
                    {'corepresentation': '1Eu', 'index': '2n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': '1Ehu', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm != n',
                'terms': [
                    {'corepresentation': '1Eg', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': '1Eg', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': '1Ehu', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm == n',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 2},
                    {'corepresentation': '1Eg', 'index': '2n', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2Cinfh#',
        'abstract_type': 'magnetic/Cinfh-1p#/group/abstract_type',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/Cinfh-1p#',
        'gap_smallgroup_id': 'double/2Cinfh#/group/gap_smallgroup_id',
        'hermann_mauguin': "^dinf/m1'",
        'magnetic_type': 'II',
        'normalizer': {'index': 2, 'symbol': "2D_infh1'"},
        'symbol': "2C_infh1'",
        'symmetry_number': 'rotation/Cinfh#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {
                    'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                    'degree': 2
                }
            ],
            'ring': 'double/2Cinfh#/invariants/binary'
        },
        'molien': 'double/2Cinfh#/invariants/molien',
        'two_vectors': 'magnetic/Cinfh-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/Cinfh-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'condition_grammar': ['always', 'J even', 'J odd', 'J < 2n', 'J >= 2n'],
        'families': [
            {
                'case': 'c',
                'family': '1Ehg',
                'from': '1/2',
                'index': 'n',
                'kramers': True,
                'rules': {
                    'electric': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'electric-toroidal': [{'condition': 'J even', 'count': 0}, {'condition': 'J odd', 'count': 1}],
                    'magnetic': [
                        {'condition': 'J even', 'count': 0},
                        {'condition': 'J odd, J < 2n', 'count': 1},
                        {'condition': 'J odd, J >= 2n', 'count': 3}
                    ],
                    'magnetic-toroidal': [
                        {'condition': 'J even, J < 2n', 'count': 1},
                        {'condition': 'J even, J >= 2n', 'count': 3},
                        {'condition': 'J odd', 'count': 0}
                    ]
                }
            },
            {
                'case': 'c',
                'family': '1Ehu',
                'from': '1/2',
                'index': 'n',
                'kramers': True,
                'rules': {
                    'electric': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'electric-toroidal': [{'condition': 'J even', 'count': 0}, {'condition': 'J odd', 'count': 1}],
                    'magnetic': [
                        {'condition': 'J even', 'count': 0},
                        {'condition': 'J odd, J < 2n', 'count': 1},
                        {'condition': 'J odd, J >= 2n', 'count': 3}
                    ],
                    'magnetic-toroidal': [
                        {'condition': 'J even, J < 2n', 'count': 1},
                        {'condition': 'J even, J >= 2n', 'count': 3},
                        {'condition': 'J odd', 'count': 0}
                    ]
                }
            }
        ],
        'file': 'data/level_couplings/2Cinfh-1p.json.gz',
        'levels': [
            {
                'alias': 'Omega_g = 1/2',
                'blocks': ['1Ehg', '2Ehg'],
                'case': 'c',
                'dimension': 2,
                'index': '1/2',
                'kramers': True,
                'level': '1Ehg',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '1', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 3, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 0, 3]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 3]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1, 0, 2]}
                }
            },
            {
                'alias': 'Omega_g = 3/2',
                'blocks': ['1Ehg', '2Ehg'],
                'case': 'c',
                'dimension': 2,
                'index': '3/2',
                'kramers': True,
                'level': '1Ehg',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '3', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 0, 3]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1, 0, 0, 0, 2]}
                }
            },
            {
                'alias': 'Omega_g = 5/2',
                'blocks': ['1Ehg', '2Ehg'],
                'case': 'c',
                'dimension': 2,
                'index': '5/2',
                'kramers': True,
                'level': '1Ehg',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '5', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'alias': 'Omega_g = 7/2',
                'blocks': ['1Ehg', '2Ehg'],
                'case': 'c',
                'dimension': 2,
                'index': '7/2',
                'kramers': True,
                'level': '1Ehg',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '7', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 0, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'alias': 'Omega_u = 1/2',
                'blocks': ['1Ehu', '2Ehu'],
                'case': 'c',
                'dimension': 2,
                'index': '1/2',
                'kramers': True,
                'level': '1Ehu',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '1', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 3, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 0, 3]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 3]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1, 0, 2]}
                }
            },
            {
                'alias': 'Omega_u = 3/2',
                'blocks': ['1Ehu', '2Ehu'],
                'case': 'c',
                'dimension': 2,
                'index': '3/2',
                'kramers': True,
                'level': '1Ehu',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '3', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 0, 3]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1, 0, 0, 0, 2]}
                }
            },
            {
                'alias': 'Omega_u = 5/2',
                'blocks': ['1Ehu', '2Ehu'],
                'case': 'c',
                'dimension': 2,
                'index': '5/2',
                'kramers': True,
                'level': '1Ehu',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '5', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'alias': 'Omega_u = 7/2',
                'blocks': ['1Ehu', '2Ehu'],
                'case': 'c',
                'dimension': 2,
                'index': '7/2',
                'kramers': True,
                'level': '1Ehu',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '7', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 0, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '1', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 3, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 0, 3]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 3]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1, 0, 2]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ag', 'multiplicity': 2},
                        {'corepresentation': '1Eg', 'index': '1', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '2', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'Ag', 'multiplicity': 2},
                        {'corepresentation': '1Eg', 'index': '1', 'multiplicity': 2},
                        {'corepresentation': '1Eg', 'index': '2', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '3', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 6,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 0, 6, 0, 6]},
                    'electric-toroidal': {'count': [0, 4, 0, 6, 0]},
                    'magnetic': {'count': [0, 6, 0, 10, 0]},
                    'magnetic-toroidal': {'count': [2, 0, 8, 0, 10]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [2, 0, 4]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 4, 0, 2]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 6, 0, 4]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [2, 0, 6, 0, 2]}
                }
            }
        ],
        'symbols': {'index': 'n', 'rank': 'J'}
    },
    'schema': 'point-group-atlas/magnetic-double/group-continuous/1',
    'spin_orbitals': 'double/2Cinfh#/spin_orbitals',
    'subduction_corepresentations': {
        'g': [
            [{'corepresentation': '1Ehg', 'index': Rational(1,2), 'multiplicity': 1}],
            [
                {'corepresentation': '1Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(3,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(5,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(7,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(9,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(11,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(13,2), 'multiplicity': 1}
            ]
        ],
        'rule': "D^(J,p) | 2C_infh1' = sum_{n=1/2..J} 1E_n,x 2E_n,x,  x = g if p=+1 else u",
        'twoJ_max': 13,
        'u': [
            [{'corepresentation': '1Ehu', 'index': Rational(1,2), 'multiplicity': 1}],
            [
                {'corepresentation': '1Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(3,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(5,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(7,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(9,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(11,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(13,2), 'multiplicity': 1}
            ]
        ]
    },
    'subgroup_classes': {
        'classes': 'magnetic/Cinfh-1p#/subgroup_classes',
        'continuous': [
            {'preimage': 'double/2Cinf#', 'sections': []},
            {'preimage': 'magnetic-double/2Cinf-1p#', 'sections': []},
            {'preimage': 'double/2Cinfh#', 'sections': []},
            {'preimage': 'magnetic-double/2Cinfh-Cinf#', 'sections': []}
        ],
        'finite': [
            {'preimage': 'double/2C1#', 'sections': ['double/C1#']},
            {'preimage': 'magnetic-double/2C1-1p#', 'sections': []},
            {'preimage': 'double/2C2#', 'sections': []},
            {'preimage': 'magnetic-double/2C2-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C2-C1#', 'sections': ['magnetic-double/C2-C1#']},
            {'preimage': 'double/2C3#', 'sections': ['double/C3#']},
            {'preimage': 'magnetic-double/2C3-1p#', 'sections': []},
            {'preimage': 'double/2C4#', 'sections': []},
            {'preimage': 'magnetic-double/2C4-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C4-C2#', 'sections': []},
            {'preimage': 'double/2C5#', 'sections': ['double/C5#']},
            {'preimage': 'magnetic-double/2C5-1p#', 'sections': []},
            {'preimage': 'double/2C6#', 'sections': []},
            {'preimage': 'magnetic-double/2C6-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C6-C3#', 'sections': ['magnetic-double/C6-C3#']},
            {'preimage': 'double/2C7#', 'sections': ['double/C7#']},
            {'preimage': 'magnetic-double/2C7-1p#', 'sections': []},
            {'preimage': 'double/2C8#', 'sections': []},
            {'preimage': 'magnetic-double/2C8-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C8-C4#', 'sections': []},
            {'preimage': 'double/2C9#', 'sections': ['double/C9#']},
            {'preimage': 'magnetic-double/2C9-1p#', 'sections': []},
            {'preimage': 'double/2C10#', 'sections': []},
            {'preimage': 'magnetic-double/2C10-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C10-C5#', 'sections': ['magnetic-double/C10-C5#']},
            {'preimage': 'double/2C11#', 'sections': ['double/C11#']},
            {'preimage': 'magnetic-double/2C11-1p#', 'sections': []},
            {'preimage': 'double/2C12#', 'sections': []},
            {'preimage': 'magnetic-double/2C12-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C12-C6#', 'sections': []},
            {'preimage': 'double/2S2#', 'sections': ['double/S2#', 'double/S2b#']},
            {'preimage': 'magnetic-double/2S2-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2S2-C1#', 'sections': []},
            {'preimage': 'double/2S4#', 'sections': []},
            {'preimage': 'magnetic-double/2S4-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2S4-C2#', 'sections': []},
            {'preimage': 'double/2S6#', 'sections': ['double/S6#', 'double/S6b#']},
            {'preimage': 'magnetic-double/2S6-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2S6-C3#', 'sections': []},
            {'preimage': 'double/2S8#', 'sections': []},
            {'preimage': 'magnetic-double/2S8-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2S8-C4#', 'sections': []},
            {'preimage': 'double/2S10#', 'sections': ['double/S10#', 'double/S10b#']},
            {'preimage': 'magnetic-double/2S10-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2S10-C5#', 'sections': []},
            {'preimage': 'double/2S12#', 'sections': []},
            {'preimage': 'magnetic-double/2S12-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2S12-C6#', 'sections': []},
            {'preimage': 'double/2S14#', 'sections': ['double/S14#', 'double/S14b#']},
            {'preimage': 'magnetic-double/2S14-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2S14-C7#', 'sections': []},
            {'preimage': 'double/2S16#', 'sections': []},
            {'preimage': 'magnetic-double/2S16-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2S16-C8#', 'sections': []},
            {'preimage': 'double/2S18#', 'sections': ['double/S18#', 'double/S18b#']},
            {'preimage': 'magnetic-double/2S18-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2S18-C9#', 'sections': []},
            {'preimage': 'double/2S20#', 'sections': []},
            {'preimage': 'magnetic-double/2S20-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2S20-C10#', 'sections': []},
            {'preimage': 'double/2S22#', 'sections': ['double/S22#', 'double/S22b#']},
            {'preimage': 'magnetic-double/2S22-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2S22-C11#', 'sections': []},
            {'preimage': 'double/2S24#', 'sections': []},
            {'preimage': 'magnetic-double/2S24-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2S24-C12#', 'sections': []},
            {'preimage': 'double/2C1h#', 'sections': []},
            {'preimage': 'magnetic-double/2C1h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C1h-C1#', 'sections': ['magnetic-double/C1h-C1#']},
            {'preimage': 'double/2C2h#', 'sections': []},
            {'preimage': 'magnetic-double/2C2h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C2h-C2#', 'sections': []},
            {'preimage': 'magnetic-double/2C2h-C1v#', 'sections': []},
            {
                'preimage': 'magnetic-double/2C2h-S2#',
                'sections': ['magnetic-double/C2h-S2#', 'magnetic-double/C2h-S2b#']
            },
            {'preimage': 'double/2C3h#', 'sections': []},
            {'preimage': 'magnetic-double/2C3h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C3h-C3#', 'sections': ['magnetic-double/C3h-C3#']},
            {'preimage': 'double/2C4h#', 'sections': []},
            {'preimage': 'magnetic-double/2C4h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C4h-C4#', 'sections': []},
            {'preimage': 'magnetic-double/2C4h-C2h#', 'sections': []},
            {'preimage': 'magnetic-double/2C4h-S4#', 'sections': []},
            {'preimage': 'double/2C5h#', 'sections': []},
            {'preimage': 'magnetic-double/2C5h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C5h-C5#', 'sections': ['magnetic-double/C5h-C5#']},
            {'preimage': 'double/2C6h#', 'sections': []},
            {'preimage': 'magnetic-double/2C6h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C6h-C6#', 'sections': []},
            {'preimage': 'magnetic-double/2C6h-C3h#', 'sections': []},
            {
                'preimage': 'magnetic-double/2C6h-S6#',
                'sections': ['magnetic-double/C6h-S6#', 'magnetic-double/C6h-S6b#']
            },
            {'preimage': 'double/2C7h#', 'sections': []},
            {'preimage': 'magnetic-double/2C7h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C7h-C7#', 'sections': ['magnetic-double/C7h-C7#']},
            {'preimage': 'double/2C8h#', 'sections': []},
            {'preimage': 'magnetic-double/2C8h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C8h-C8#', 'sections': []},
            {'preimage': 'magnetic-double/2C8h-C4h#', 'sections': []},
            {'preimage': 'magnetic-double/2C8h-S8#', 'sections': []},
            {'preimage': 'double/2C9h#', 'sections': []},
            {'preimage': 'magnetic-double/2C9h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C9h-C9#', 'sections': ['magnetic-double/C9h-C9#']},
            {'preimage': 'double/2C10h#', 'sections': []},
            {'preimage': 'magnetic-double/2C10h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C10h-C10#', 'sections': []},
            {'preimage': 'magnetic-double/2C10h-C5h#', 'sections': []},
            {
                'preimage': 'magnetic-double/2C10h-S10#',
                'sections': ['magnetic-double/C10h-S10#', 'magnetic-double/C10h-S10b#']
            },
            {'preimage': 'double/2C11h#', 'sections': []},
            {'preimage': 'magnetic-double/2C11h-1p#', 'sections': []},
            {
                'preimage': 'magnetic-double/2C11h-C11#',
                'sections': ['magnetic-double/C11h-C11#']
            },
            {'preimage': 'double/2C12h#', 'sections': []},
            {'preimage': 'magnetic-double/2C12h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C12h-C12#', 'sections': []},
            {'preimage': 'magnetic-double/2C12h-C6h#', 'sections': []},
            {'preimage': 'magnetic-double/2C12h-S12#', 'sections': []}
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': '1Ehg',
            'index': 'n',
            'symmetrized_cube': [
                {'corepresentation': '1Ehg', 'index': 'n', 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': '3n', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': '2n', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': '1Ehu',
            'index': 'n',
            'symmetrized_cube': [
                {'corepresentation': '1Ehu', 'index': 'n', 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': '3n', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': '2n', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2Cinfh#/character_functions/irrep_families',
    'vector_corepresentations': 'magnetic/Cinfh-1p#/corepresentations',
    'vector_products': 'magnetic/Cinfh-1p#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 12, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 12, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 0, '1,3': 16, '2,1': 0, '2,2': 8, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1/2',
            'level': '1Ehg',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 3]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 6, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 6, '1,3': 6, '2,1': 6, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 6, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 10, '2,1': 0, '2,2': 8, '3,1': 10},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '3/2',
            'level': '1Ehg',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '5/2',
            'level': '1Ehg',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '7/2',
            'level': '1Ehg',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 12, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 12, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 0, '1,3': 16, '2,1': 0, '2,2': 8, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1/2',
            'level': '1Ehu',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 3]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 6, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 6, '1,3': 6, '2,1': 6, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 6, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 10, '2,1': 0, '2,2': 8, '3,1': 10},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '3/2',
            'level': '1Ehu',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '5/2',
            'level': '1Ehu',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '7/2',
            'level': '1Ehu',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 12, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 12, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 0, '1,3': 16, '2,1': 0, '2,2': 8, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 3]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 30, '1,3': 0, '2,1': 0, '2,2': 38, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 30, '1,3': 30, '2,1': 30, '2,2': 38, '3,1': 30},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 30, '2,2': 38, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 16, '1,2': 0, '1,3': 44, '2,1': 0, '2,2': 38, '3,1': 44},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [2, 2, 2]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [2, 6, 4, 4]},
                'polar_even': {'denominator': [2, 2], 'numerator': [2, 0, 4]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [2, 0, 4]}
            }
        }
    ]
}
