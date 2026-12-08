# 2Dinfh-1p (2D_infh1'): data/json/2Dinfh-1p.json as a Python dict of SymPy values.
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
            'component': 'c2p',
            'inverse': {'component': 'c2p', 'same': True},
            'square': {'component': 'Cphi', 'turn': [0, 1]}
        },
        {
            'component': 'iCphi',
            'inverse': {'component': 'iCphi', 't_multiplier': -1, 't_offset': [1, 1]},
            'square': {'component': 'Cphi', 't_multiplier': 2, 't_offset': [1, 1]}
        },
        {
            'component': 'sv',
            'inverse': {'component': 'sv', 'same': True},
            'square': {'component': 'Cphi', 'turn': [0, 1]}
        }
    ],
    'class_space': 'double/2Dinfh#/character_functions/class_space',
    'clebsch_gordan': {
        'corepresentations': ['A1g', 'A2g', 'Eg', 'A1u', 'A2u', 'Eu', 'Ehg', 'Ehu'],
        'group': "2D_infh1'",
        'kind': 'family-law',
        'products': [
            {
                'a': {'corepresentation': 'A1g'},
                'b': {'corepresentation': 'Ehg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehg', 'index': 'n'},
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
                'a': {'corepresentation': 'A1g'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehu', 'index': 'n'},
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
                'a': {'corepresentation': 'A2g'},
                'b': {'corepresentation': 'Ehg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehg', 'index': 'n'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'A2g'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehu', 'index': 'n'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Eg', 'index': 'm'},
                'b': {'corepresentation': 'Ehg', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehg', 'index': 'm+n'},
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
                'a': {'corepresentation': 'Eg', 'index': 'm'},
                'b': {'corepresentation': 'Ehg', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehg', 'index': 'm+n'},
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
                'a': {'corepresentation': 'Eg', 'index': 'm'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehu', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehu', 'index': 'm+n'},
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
                'a': {'corepresentation': 'Eg', 'index': 'm'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehu', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehu', 'index': 'm+n'},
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
                'a': {'corepresentation': 'A1u'},
                'b': {'corepresentation': 'Ehg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehu', 'index': 'n'},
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
                'a': {'corepresentation': 'A1u'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehg', 'index': 'n'},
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
                'a': {'corepresentation': 'A2u'},
                'b': {'corepresentation': 'Ehg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehu', 'index': 'n'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'A2u'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehg', 'index': 'n'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Eu', 'index': 'm'},
                'b': {'corepresentation': 'Ehg', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehu', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehu', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Eu', 'index': 'm'},
                'b': {'corepresentation': 'Ehg', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehu', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehu', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Eu', 'index': 'm'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Eu', 'index': 'm'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ehg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Ehg', 'index': 'm'},
                'b': {'corepresentation': 'Ehg', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eg', 'index': 'm+n'},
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
                'a': {'corepresentation': 'Ehg', 'index': 'm'},
                'b': {'corepresentation': 'Ehg', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': {'corepresentation': 'A1g'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': {'corepresentation': 'A2g'},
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
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eg', 'index': '2n'},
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
                'a': {'corepresentation': 'Ehg', 'index': 'm'},
                'b': {'corepresentation': 'Ehg', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eg', 'index': 'm+n'},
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
                'a': {'corepresentation': 'Ehg', 'index': 'm'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eu', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eu', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Ehg', 'index': 'm'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': {'corepresentation': 'A1u'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': {'corepresentation': 'A2u'},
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
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eu', 'index': '2n'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Ehg', 'index': 'm'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eu', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eu', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Ehu', 'index': 'm'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eg', 'index': 'm+n'},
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
                'a': {'corepresentation': 'Ehu', 'index': 'm'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': {'corepresentation': 'A1g'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': {'corepresentation': 'A2g'},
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
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eg', 'index': '2n'},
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
                'a': {'corepresentation': 'Ehu', 'index': 'm'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eg', 'index': 'm+n'},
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
            'every block satisfies (D1(h) (x) D2(h)) C = C D(h) for h in 2H and (U1 (x) U2) C = C* U for the representative, U = N in case (a); its rows and coefficients are the same at every index pair of its condition',
            'the rule of section 38: in a square the exchange-symmetric copies first, then the antisymmetric ones; otherwise row order; at multiplicity 1 the first nonzero entry of column 1 has a positive real part or is i times a positive number (case a), or is positive (case c)',
            'A_1g (x) E_n,g, a vector and a spinor factor: E_n,g |1> = e1 f1, |2> = e1 f2',
            'A_1g (x) E_n,u, a vector and a spinor factor: E_n,u |1> = e1 f1, |2> = e1 f2',
            'A_2g (x) E_n,g, a vector and a spinor factor: E_n,g |1> = i e1 f1, |2> = -i e1 f2',
            'A_2g (x) E_n,u, a vector and a spinor factor: E_n,u |1> = i e1 f1, |2> = -i e1 f2',
            'E_mg (x) E_n,g, a vector and a spinor factor, m > n: E_(m-n),g |1> = e1 f2, |2> = -e2 f1; E_(m+n),g |1> = e1 f1, |2> = e2 f2',
            'E_mg (x) E_n,g, a vector and a spinor factor, m < n: E_(n-m),g |1> = e2 f1, |2> = e1 f2; E_(m+n),g |1> = e1 f1, |2> = e2 f2',
            'E_mg (x) E_n,u, a vector and a spinor factor, m > n: E_(m-n),u |1> = e1 f2, |2> = -e2 f1; E_(m+n),u |1> = e1 f1, |2> = e2 f2',
            'E_mg (x) E_n,u, a vector and a spinor factor, m < n: E_(n-m),u |1> = e2 f1, |2> = e1 f2; E_(m+n),u |1> = e1 f1, |2> = e2 f2',
            'A_1u (x) E_n,g, a vector and a spinor factor: E_n,u |1> = e1 f1, |2> = e1 f2',
            'A_1u (x) E_n,u, a vector and a spinor factor: E_n,g |1> = e1 f1, |2> = e1 f2',
            'A_2u (x) E_n,g, a vector and a spinor factor: E_n,u |1> = i e1 f1, |2> = -i e1 f2',
            'A_2u (x) E_n,u, a vector and a spinor factor: E_n,g |1> = i e1 f1, |2> = -i e1 f2',
            'E_mu (x) E_n,g, a vector and a spinor factor, m > n: E_(m-n),u |1> = i e1 f2, |2> = i e2 f1; E_(m+n),u |1> = i e1 f1, |2> = -i e2 f2',
            'E_mu (x) E_n,g, a vector and a spinor factor, m < n: E_(n-m),u |1> = i e2 f1, |2> = -i e1 f2; E_(m+n),u |1> = i e1 f1, |2> = -i e2 f2',
            'E_mu (x) E_n,u, a vector and a spinor factor, m > n: E_(m-n),g |1> = i e1 f2, |2> = i e2 f1; E_(m+n),g |1> = i e1 f1, |2> = -i e2 f2',
            'E_mu (x) E_n,u, a vector and a spinor factor, m < n: E_(n-m),g |1> = i e2 f1, |2> = -i e1 f2; E_(m+n),g |1> = i e1 f1, |2> = -i e2 f2',
            'E_m,g (x) E_n,g, two spinor factors, m > n: E_(m-n)g |1> = e1 f2, |2> = -e2 f1; E_(m+n)g |1> = e1 f1, |2> = e2 f2',
            'E_m,g (x) E_n,g, two spinor factors, m == n: A_1g |1> = (e1 f2 - e2 f1)/sqrt2; A_2g |1> = (i e1 f2 + i e2 f1)/sqrt2; E_2ng |1> = e1 f1, |2> = e2 f2',
            'E_m,g (x) E_n,g, two spinor factors, m < n: E_(n-m)g |1> = e2 f1, |2> = -e1 f2; E_(m+n)g |1> = e1 f1, |2> = e2 f2',
            'E_m,g (x) E_n,u, two spinor factors, m > n: E_(m-n)u |1> = i e1 f2, |2> = i e2 f1; E_(m+n)u |1> = i e1 f1, |2> = -i e2 f2',
            'E_m,g (x) E_n,u, two spinor factors, m == n: A_1u |1> = (e1 f2 - e2 f1)/sqrt2; A_2u |1> = (i e1 f2 + i e2 f1)/sqrt2; E_2nu |1> = i e1 f1, |2> = -i e2 f2',
            'E_m,g (x) E_n,u, two spinor factors, m < n: E_(n-m)u |1> = i e2 f1, |2> = i e1 f2; E_(m+n)u |1> = i e1 f1, |2> = -i e2 f2',
            'E_m,u (x) E_n,u, two spinor factors, m > n: E_(m-n)g |1> = e1 f2, |2> = -e2 f1; E_(m+n)g |1> = e1 f1, |2> = e2 f2',
            'E_m,u (x) E_n,u, two spinor factors, m == n: A_1g |1> = (e1 f2 - e2 f1)/sqrt2; A_2g |1> = (i e1 f2 + i e2 f1)/sqrt2; E_2ng |1> = e1 f1, |2> = e2 f2',
            'E_m,u (x) E_n,u, two spinor factors, m < n: E_(n-m)g |1> = e2 f1, |2> = -e1 f2; E_(m+n)g |1> = e1 f1, |2> = e2 f2'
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
                'c2p': {'f': 'trig', 'terms': [], 'var': 'psi'},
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
                },
                'sv': {'f': 'trig', 'terms': [], 'var': 'psi'}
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
                'c2p': {'f': 'trig', 'terms': [], 'var': 'psi'},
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
                },
                'sv': {'f': 'trig', 'terms': [], 'var': 'psi'}
            }
        ],
        'classes': [
            {'component': 'Cphi', 't0': [0, 1], 't1': [1, 1]},
            {'component': 'c2p'},
            {'component': 'iCphi', 't0': [0, 1], 't1': [1, 1]},
            {'component': 'sv'}
        ],
        'rows': [['Ehg'], ['Ehu']]
    },
    'corepresentations': [
        {
            'N': {'antidiag': ['1', '-1'], 'form': 'anti-diagonal'},
            'case': 'a',
            'family': 'Ehg',
            'index': 'n'
        },
        {
            'N': {'antidiag': ['1', '-1'], 'form': 'anti-diagonal'},
            'case': 'a',
            'family': 'Ehu',
            'index': 'n'
        }
    ],
    'domain': 'continuous',
    'fusion': {
        'condition_grammar': ['always', 'm == n', 'm != n', 'm > n', 'm < n'],
        'corepresentations': ['A1g', 'A2g', 'Eg', 'A1u', 'A2u', 'Eu', 'Ehg', 'Ehu'],
        'index_grammar': ['m', 'n', 'm+n', 'm-n', 'n-m', '|m-n|', '2n'],
        'index_symbols': {'a': 'm', 'b': 'n', 'square': 'n'},
        'kind': 'family-law',
        'rules': [
            {
                'a': {'corepresentation': 'A1g'},
                'b': {'corepresentation': 'Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Ehg', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A1g'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Ehu', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A2g'},
                'b': {'corepresentation': 'Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Ehg', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A2g'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Ehu', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'Eg', 'index': 'm'},
                'b': {'corepresentation': 'Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [
                    {'corepresentation': 'Ehg', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': 'Ehg', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': 'Eg', 'index': 'm'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [
                    {'corepresentation': 'Ehu', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': 'Ehu', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': 'A1u'},
                'b': {'corepresentation': 'Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Ehu', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A1u'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Ehg', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A2u'},
                'b': {'corepresentation': 'Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Ehu', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A2u'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Ehg', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'Eu', 'index': 'm'},
                'b': {'corepresentation': 'Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [
                    {'corepresentation': 'Ehu', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': 'Ehu', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': 'Eu', 'index': 'm'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [
                    {'corepresentation': 'Ehg', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': 'Ehg', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': 'Ehg', 'index': 'm'},
                'b': {'corepresentation': 'Ehg', 'index': 'n'},
                'condition': 'm != n',
                'terms': [
                    {'corepresentation': 'Eg', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': 'Eg', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': 'Ehg', 'index': 'm'},
                'b': {'corepresentation': 'Ehg', 'index': 'n'},
                'condition': 'm == n',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'Eg', 'index': '2n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': 'Ehg', 'index': 'm'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'm != n',
                'terms': [
                    {'corepresentation': 'Eu', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': 'Eu', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': 'Ehg', 'index': 'm'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'm == n',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'Eu', 'index': '2n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': 'Ehu', 'index': 'm'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'm != n',
                'terms': [
                    {'corepresentation': 'Eg', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': 'Eg', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': 'Ehu', 'index': 'm'},
                'b': {'corepresentation': 'Ehu', 'index': 'n'},
                'condition': 'm == n',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'Eg', 'index': '2n', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2Dinfh#',
        'abstract_type': 'Pin^-(2) o Z_4 x Z_2',
        'centralizer': {
            'normalizer_index': {'reason': 'continuous-group', 'value': None},
            'symbol': "2C_i1'"
        },
        'cover_of': 'magnetic/Dinfh-1p#',
        'gap_smallgroup_id': 'double/2Dinfh#/group/gap_smallgroup_id',
        'hermann_mauguin': "^dinf/mm1'",
        'magnetic_type': 'II',
        'normalizer': {'index': 1, 'symbol': "2D_infh1'"},
        'symbol': "2D_infh1'",
        'symmetry_number': 'rotation/Dinfh#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [{'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4}],
            'ring': 'double/2Dinfh#/invariants/binary'
        },
        'molien': 'double/2Dinfh#/invariants/molien',
        'two_vectors': 'magnetic/Dinfh-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/Dinfh-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'condition_grammar': ['always', 'J even', 'J odd', 'J < 2n', 'J >= 2n'],
        'families': [
            {
                'case': 'a',
                'family': 'Ehg',
                'from': '1/2',
                'index': 'n',
                'kramers': True,
                'rules': {
                    'electric': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [
                        {'condition': 'J even', 'count': 0},
                        {'condition': 'J odd, J < 2n', 'count': 1},
                        {'condition': 'J odd, J >= 2n', 'count': 2}
                    ],
                    'magnetic-toroidal': [
                        {'condition': 'J even, J < 2n', 'count': 0},
                        {'condition': 'J even, J >= 2n', 'count': 1},
                        {'condition': 'J odd', 'count': 0}
                    ]
                }
            },
            {
                'case': 'a',
                'family': 'Ehu',
                'from': '1/2',
                'index': 'n',
                'kramers': True,
                'rules': {
                    'electric': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [
                        {'condition': 'J even', 'count': 0},
                        {'condition': 'J odd, J < 2n', 'count': 1},
                        {'condition': 'J odd, J >= 2n', 'count': 2}
                    ],
                    'magnetic-toroidal': [
                        {'condition': 'J even, J < 2n', 'count': 0},
                        {'condition': 'J even, J >= 2n', 'count': 1},
                        {'condition': 'J odd', 'count': 0}
                    ]
                }
            }
        ],
        'file': 'data/level_couplings/2Dinfh-1p.json.gz',
        'levels': [
            {
                'alias': 'Omega_g = 1/2',
                'case': 'a',
                'dimension': 2,
                'index': '1/2',
                'kramers': True,
                'level': 'Ehg',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '1', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [2], 'numerator': [0, 2]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 0, 1]}
                }
            },
            {
                'alias': 'Omega_g = 3/2',
                'case': 'a',
                'dimension': 2,
                'index': '3/2',
                'kramers': True,
                'level': 'Ehg',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '3', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'alias': 'Omega_g = 5/2',
                'case': 'a',
                'dimension': 2,
                'index': '5/2',
                'kramers': True,
                'level': 'Ehg',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '5', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'alias': 'Omega_g = 7/2',
                'case': 'a',
                'dimension': 2,
                'index': '7/2',
                'kramers': True,
                'level': 'Ehg',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '7', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'alias': 'Omega_u = 1/2',
                'case': 'a',
                'dimension': 2,
                'index': '1/2',
                'kramers': True,
                'level': 'Ehu',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '1', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [2], 'numerator': [0, 2]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 0, 1]}
                }
            },
            {
                'alias': 'Omega_u = 3/2',
                'case': 'a',
                'dimension': 2,
                'index': '3/2',
                'kramers': True,
                'level': 'Ehu',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '3', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'alias': 'Omega_u = 5/2',
                'case': 'a',
                'dimension': 2,
                'index': '5/2',
                'kramers': True,
                'level': 'Ehu',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '5', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'alias': 'Omega_u = 7/2',
                'case': 'a',
                'dimension': 2,
                'index': '7/2',
                'kramers': True,
                'level': 'Ehu',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '7', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '1', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [2], 'numerator': [0, 2]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 0, 1]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 2},
                        {'corepresentation': 'Eg', 'index': '1', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '2', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 2},
                        {'corepresentation': 'Eg', 'index': '1', 'multiplicity': 2},
                        {'corepresentation': 'Eg', 'index': '2', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '3', 'multiplicity': 1}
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
                    'electric': {'count': [2, 0, 4, 0, 4]},
                    'electric-toroidal': {'count': [0, 1, 0, 2, 0]},
                    'magnetic': {'count': [0, 4, 0, 6, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 3, 0, 4]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [2, 0, 2]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 4, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 0, 3, 0, 1]}
                }
            }
        ],
        'symbols': {'index': 'n', 'rank': 'J'}
    },
    'schema': 'point-group-atlas/magnetic-double/group-continuous/1',
    'spin_orbitals': 'double/2Dinfh#/spin_orbitals',
    'subduction_corepresentations': {
        'g': [
            [{'corepresentation': 'Ehg', 'index': Rational(1,2), 'multiplicity': 1}],
            [
                {'corepresentation': 'Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(3,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(5,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(7,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(9,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(11,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': Rational(13,2), 'multiplicity': 1}
            ]
        ],
        'rule': "D^(J,p) | 2D_infh1' = sum_{n=1/2..J} E_n,x,  x = g if p=+1 else u",
        'twoJ_max': 13,
        'u': [
            [{'corepresentation': 'Ehu', 'index': Rational(1,2), 'multiplicity': 1}],
            [
                {'corepresentation': 'Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(3,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(5,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(7,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(9,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(11,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': Rational(13,2), 'multiplicity': 1}
            ]
        ]
    },
    'subgroup_classes': {
        'classes': 'magnetic/Dinfh-1p#/subgroup_classes',
        'continuous': [
            {'preimage': 'double/2Cinf#', 'sections': []},
            {'preimage': 'magnetic-double/2Cinf-1p#', 'sections': []},
            {'preimage': 'double/2Cinfh#', 'sections': []},
            {'preimage': 'magnetic-double/2Cinfh-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2Cinfh-Cinf#', 'sections': []},
            {'preimage': 'double/2Cinfv#', 'sections': []},
            {'preimage': 'magnetic-double/2Cinfv-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2Cinfv-Cinf#', 'sections': []},
            {'preimage': 'double/2Dinf#', 'sections': []},
            {'preimage': 'magnetic-double/2Dinf-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2Dinf-Cinf#', 'sections': []},
            {'preimage': 'double/2Dinfh#', 'sections': []},
            {'preimage': 'magnetic-double/2Dinfh-Dinf#', 'sections': []},
            {'preimage': 'magnetic-double/2Dinfh-Cinfh#', 'sections': []},
            {'preimage': 'magnetic-double/2Dinfh-Cinfv#', 'sections': []}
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
            {'preimage': 'magnetic-double/2C12h-S12#', 'sections': []},
            {'preimage': 'double/2C1v#', 'sections': []},
            {'preimage': 'magnetic-double/2C1v-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C1v-C1#', 'sections': ['magnetic-double/C1v-C1#']},
            {'preimage': 'double/2C2v#', 'sections': []},
            {'preimage': 'magnetic-double/2C2v-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C2v-C2#', 'sections': []},
            {'preimage': 'magnetic-double/2C2v-C1v#', 'sections': []},
            {'preimage': 'double/2C3v#', 'sections': []},
            {'preimage': 'magnetic-double/2C3v-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C3v-C3#', 'sections': ['magnetic-double/C3v-C3#']},
            {'preimage': 'double/2C4v#', 'sections': []},
            {'preimage': 'magnetic-double/2C4v-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C4v-C4#', 'sections': []},
            {'preimage': 'magnetic-double/2C4v-C2v#', 'sections': []},
            {'preimage': 'double/2C5v#', 'sections': []},
            {'preimage': 'magnetic-double/2C5v-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C5v-C5#', 'sections': ['magnetic-double/C5v-C5#']},
            {'preimage': 'double/2C6v#', 'sections': []},
            {'preimage': 'magnetic-double/2C6v-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C6v-C6#', 'sections': []},
            {'preimage': 'magnetic-double/2C6v-C3v#', 'sections': []},
            {'preimage': 'double/2C7v#', 'sections': []},
            {'preimage': 'magnetic-double/2C7v-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C7v-C7#', 'sections': ['magnetic-double/C7v-C7#']},
            {'preimage': 'double/2C8v#', 'sections': []},
            {'preimage': 'magnetic-double/2C8v-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C8v-C8#', 'sections': []},
            {'preimage': 'magnetic-double/2C8v-C4v#', 'sections': []},
            {'preimage': 'double/2C9v#', 'sections': []},
            {'preimage': 'magnetic-double/2C9v-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C9v-C9#', 'sections': ['magnetic-double/C9v-C9#']},
            {'preimage': 'double/2C10v#', 'sections': []},
            {'preimage': 'magnetic-double/2C10v-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C10v-C10#', 'sections': []},
            {'preimage': 'magnetic-double/2C10v-C5v#', 'sections': []},
            {'preimage': 'double/2C11v#', 'sections': []},
            {'preimage': 'magnetic-double/2C11v-1p#', 'sections': []},
            {
                'preimage': 'magnetic-double/2C11v-C11#',
                'sections': ['magnetic-double/C11v-C11#']
            },
            {'preimage': 'double/2C12v#', 'sections': []},
            {'preimage': 'magnetic-double/2C12v-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C12v-C12#', 'sections': []},
            {'preimage': 'magnetic-double/2C12v-C6v#', 'sections': []},
            {'preimage': 'double/2D1#', 'sections': []},
            {'preimage': 'magnetic-double/2D1-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D1-C1#', 'sections': ['magnetic-double/D1-C1#']},
            {'preimage': 'double/2D2#', 'sections': []},
            {'preimage': 'magnetic-double/2D2-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D2-C2#', 'sections': []},
            {'preimage': 'magnetic-double/2D2-C2#', 'sections': []},
            {'preimage': 'double/2D3#', 'sections': []},
            {'preimage': 'magnetic-double/2D3-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D3-C3#', 'sections': ['magnetic-double/D3-C3#']},
            {'preimage': 'double/2D4#', 'sections': []},
            {'preimage': 'magnetic-double/2D4-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D4-C4#', 'sections': []},
            {'preimage': 'magnetic-double/2D4-D2#', 'sections': []},
            {'preimage': 'double/2D5#', 'sections': []},
            {'preimage': 'magnetic-double/2D5-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D5-C5#', 'sections': ['magnetic-double/D5-C5#']},
            {'preimage': 'double/2D6#', 'sections': []},
            {'preimage': 'magnetic-double/2D6-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D6-C6#', 'sections': []},
            {'preimage': 'magnetic-double/2D6-D3#', 'sections': []},
            {'preimage': 'double/2D7#', 'sections': []},
            {'preimage': 'magnetic-double/2D7-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D7-C7#', 'sections': ['magnetic-double/D7-C7#']},
            {'preimage': 'double/2D8#', 'sections': []},
            {'preimage': 'magnetic-double/2D8-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D8-C8#', 'sections': []},
            {'preimage': 'magnetic-double/2D8-D4#', 'sections': []},
            {'preimage': 'double/2D9#', 'sections': []},
            {'preimage': 'magnetic-double/2D9-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D9-C9#', 'sections': ['magnetic-double/D9-C9#']},
            {'preimage': 'double/2D10#', 'sections': []},
            {'preimage': 'magnetic-double/2D10-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D10-C10#', 'sections': []},
            {'preimage': 'magnetic-double/2D10-D5#', 'sections': []},
            {'preimage': 'double/2D11#', 'sections': []},
            {'preimage': 'magnetic-double/2D11-1p#', 'sections': []},
            {
                'preimage': 'magnetic-double/2D11-C11#',
                'sections': ['magnetic-double/D11-C11#']
            },
            {'preimage': 'double/2D12#', 'sections': []},
            {'preimage': 'magnetic-double/2D12-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D12-C12#', 'sections': []},
            {'preimage': 'magnetic-double/2D12-D6#', 'sections': []},
            {'preimage': 'double/2D1h#', 'sections': []},
            {'preimage': 'magnetic-double/2D1h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D1h-C2#', 'sections': []},
            {'preimage': 'magnetic-double/2D1h-C1v#', 'sections': []},
            {'preimage': 'magnetic-double/2D1h-C1v#', 'sections': []},
            {'preimage': 'double/2D2h#', 'sections': []},
            {'preimage': 'magnetic-double/2D2h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D2h-D2#', 'sections': []},
            {'preimage': 'magnetic-double/2D2h-C2h#', 'sections': []},
            {'preimage': 'magnetic-double/2D2h-C2v#', 'sections': []},
            {'preimage': 'magnetic-double/2D2h-C2v#', 'sections': []},
            {'preimage': 'magnetic-double/2D2h-C2h#', 'sections': []},
            {'preimage': 'double/2D3h#', 'sections': []},
            {'preimage': 'magnetic-double/2D3h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D3h-D3#', 'sections': []},
            {'preimage': 'magnetic-double/2D3h-C3h#', 'sections': []},
            {'preimage': 'magnetic-double/2D3h-C3v#', 'sections': []},
            {'preimage': 'double/2D4h#', 'sections': []},
            {'preimage': 'magnetic-double/2D4h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D4h-D4#', 'sections': []},
            {'preimage': 'magnetic-double/2D4h-C4h#', 'sections': []},
            {'preimage': 'magnetic-double/2D4h-C4v#', 'sections': []},
            {'preimage': 'magnetic-double/2D4h-D2h#', 'sections': []},
            {'preimage': 'magnetic-double/2D4h-D2d#', 'sections': []},
            {'preimage': 'double/2D5h#', 'sections': []},
            {'preimage': 'magnetic-double/2D5h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D5h-D5#', 'sections': []},
            {'preimage': 'magnetic-double/2D5h-C5h#', 'sections': []},
            {'preimage': 'magnetic-double/2D5h-C5v#', 'sections': []},
            {'preimage': 'double/2D6h#', 'sections': []},
            {'preimage': 'magnetic-double/2D6h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D6h-D6#', 'sections': []},
            {'preimage': 'magnetic-double/2D6h-C6h#', 'sections': []},
            {'preimage': 'magnetic-double/2D6h-C6v#', 'sections': []},
            {'preimage': 'magnetic-double/2D6h-D3h#', 'sections': []},
            {'preimage': 'magnetic-double/2D6h-D3d#', 'sections': []},
            {'preimage': 'double/2D7h#', 'sections': []},
            {'preimage': 'magnetic-double/2D7h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D7h-D7#', 'sections': []},
            {'preimage': 'magnetic-double/2D7h-C7h#', 'sections': []},
            {'preimage': 'magnetic-double/2D7h-C7v#', 'sections': []},
            {'preimage': 'double/2D8h#', 'sections': []},
            {'preimage': 'magnetic-double/2D8h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D8h-D8#', 'sections': []},
            {'preimage': 'magnetic-double/2D8h-C8h#', 'sections': []},
            {'preimage': 'magnetic-double/2D8h-C8v#', 'sections': []},
            {'preimage': 'magnetic-double/2D8h-D4h#', 'sections': []},
            {'preimage': 'magnetic-double/2D8h-D4d#', 'sections': []},
            {'preimage': 'double/2D9h#', 'sections': []},
            {'preimage': 'magnetic-double/2D9h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D9h-D9#', 'sections': []},
            {'preimage': 'magnetic-double/2D9h-C9h#', 'sections': []},
            {'preimage': 'magnetic-double/2D9h-C9v#', 'sections': []},
            {'preimage': 'double/2D10h#', 'sections': []},
            {'preimage': 'magnetic-double/2D10h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D10h-D10#', 'sections': []},
            {'preimage': 'magnetic-double/2D10h-C10h#', 'sections': []},
            {'preimage': 'magnetic-double/2D10h-C10v#', 'sections': []},
            {'preimage': 'magnetic-double/2D10h-D5h#', 'sections': []},
            {'preimage': 'magnetic-double/2D10h-D5d#', 'sections': []},
            {'preimage': 'double/2D11h#', 'sections': []},
            {'preimage': 'magnetic-double/2D11h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D11h-D11#', 'sections': []},
            {'preimage': 'magnetic-double/2D11h-C11h#', 'sections': []},
            {'preimage': 'magnetic-double/2D11h-C11v#', 'sections': []},
            {'preimage': 'double/2D12h#', 'sections': []},
            {'preimage': 'magnetic-double/2D12h-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D12h-D12#', 'sections': []},
            {'preimage': 'magnetic-double/2D12h-C12h#', 'sections': []},
            {'preimage': 'magnetic-double/2D12h-C12v#', 'sections': []},
            {'preimage': 'magnetic-double/2D12h-D6h#', 'sections': []},
            {'preimage': 'magnetic-double/2D12h-D6d#', 'sections': []},
            {'preimage': 'double/2D1d#', 'sections': []},
            {'preimage': 'magnetic-double/2D1d-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D1d-C2#', 'sections': []},
            {
                'preimage': 'magnetic-double/2D1d-S2#',
                'sections': ['magnetic-double/D1d-S2#', 'magnetic-double/D1d-S2b#']
            },
            {'preimage': 'magnetic-double/2D1d-C1v#', 'sections': []},
            {'preimage': 'double/2D2d#', 'sections': []},
            {'preimage': 'magnetic-double/2D2d-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D2d-D2#', 'sections': []},
            {'preimage': 'magnetic-double/2D2d-S4#', 'sections': []},
            {'preimage': 'magnetic-double/2D2d-C2v#', 'sections': []},
            {'preimage': 'double/2D3d#', 'sections': []},
            {'preimage': 'magnetic-double/2D3d-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D3d-D3#', 'sections': []},
            {
                'preimage': 'magnetic-double/2D3d-S6#',
                'sections': ['magnetic-double/D3d-S6#', 'magnetic-double/D3d-S6b#']
            },
            {'preimage': 'magnetic-double/2D3d-C3v#', 'sections': []},
            {'preimage': 'double/2D4d#', 'sections': []},
            {'preimage': 'magnetic-double/2D4d-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D4d-D4#', 'sections': []},
            {'preimage': 'magnetic-double/2D4d-S8#', 'sections': []},
            {'preimage': 'magnetic-double/2D4d-C4v#', 'sections': []},
            {'preimage': 'double/2D5d#', 'sections': []},
            {'preimage': 'magnetic-double/2D5d-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D5d-D5#', 'sections': []},
            {
                'preimage': 'magnetic-double/2D5d-S10#',
                'sections': ['magnetic-double/D5d-S10#', 'magnetic-double/D5d-S10b#']
            },
            {'preimage': 'magnetic-double/2D5d-C5v#', 'sections': []},
            {'preimage': 'double/2D6d#', 'sections': []},
            {'preimage': 'magnetic-double/2D6d-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D6d-D6#', 'sections': []},
            {'preimage': 'magnetic-double/2D6d-S12#', 'sections': []},
            {'preimage': 'magnetic-double/2D6d-C6v#', 'sections': []},
            {'preimage': 'double/2D7d#', 'sections': []},
            {'preimage': 'magnetic-double/2D7d-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D7d-D7#', 'sections': []},
            {
                'preimage': 'magnetic-double/2D7d-S14#',
                'sections': ['magnetic-double/D7d-S14#', 'magnetic-double/D7d-S14b#']
            },
            {'preimage': 'magnetic-double/2D7d-C7v#', 'sections': []},
            {'preimage': 'double/2D8d#', 'sections': []},
            {'preimage': 'magnetic-double/2D8d-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D8d-D8#', 'sections': []},
            {'preimage': 'magnetic-double/2D8d-S16#', 'sections': []},
            {'preimage': 'magnetic-double/2D8d-C8v#', 'sections': []},
            {'preimage': 'double/2D9d#', 'sections': []},
            {'preimage': 'magnetic-double/2D9d-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D9d-D9#', 'sections': []},
            {
                'preimage': 'magnetic-double/2D9d-S18#',
                'sections': ['magnetic-double/D9d-S18#', 'magnetic-double/D9d-S18b#']
            },
            {'preimage': 'magnetic-double/2D9d-C9v#', 'sections': []},
            {'preimage': 'double/2D10d#', 'sections': []},
            {'preimage': 'magnetic-double/2D10d-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D10d-D10#', 'sections': []},
            {'preimage': 'magnetic-double/2D10d-S20#', 'sections': []},
            {'preimage': 'magnetic-double/2D10d-C10v#', 'sections': []},
            {'preimage': 'double/2D11d#', 'sections': []},
            {'preimage': 'magnetic-double/2D11d-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D11d-D11#', 'sections': []},
            {
                'preimage': 'magnetic-double/2D11d-S22#',
                'sections': ['magnetic-double/D11d-S22#', 'magnetic-double/D11d-S22b#']
            },
            {'preimage': 'magnetic-double/2D11d-C11v#', 'sections': []},
            {'preimage': 'double/2D12d#', 'sections': []},
            {'preimage': 'magnetic-double/2D12d-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D12d-D12#', 'sections': []},
            {'preimage': 'magnetic-double/2D12d-S24#', 'sections': []},
            {'preimage': 'magnetic-double/2D12d-C12v#', 'sections': []}
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'Ehg',
            'index': 'n',
            'symmetrized_cube': [
                {'corepresentation': 'Ehg', 'index': 'n', 'multiplicity': 1},
                {'corepresentation': 'Ehg', 'index': '3n', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': '2n', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'Ehu',
            'index': 'n',
            'symmetrized_cube': [
                {'corepresentation': 'Ehu', 'index': 'n', 'multiplicity': 1},
                {'corepresentation': 'Ehu', 'index': '3n', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': '2n', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2Dinfh#/character_functions/irrep_families',
    'vector_corepresentations': 'magnetic/Dinfh-1p#/corepresentations',
    'vector_products': 'magnetic/Dinfh-1p#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 7, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 7, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1/2',
            'level': 'Ehg',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 4, '2,1': 4, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '3/2',
            'level': 'Ehg',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '5/2',
            'level': 'Ehg',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '7/2',
            'level': 'Ehg',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 7, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 7, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1/2',
            'level': 'Ehu',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 4, '2,1': 4, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '3/2',
            'level': 'Ehu',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '5/2',
            'level': 'Ehu',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '7/2',
            'level': 'Ehu',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 7, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 7, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 17, '1,3': 0, '2,1': 0, '2,2': 23, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 17, '1,3': 17, '2,1': 17, '2,2': 23, '3,1': 17},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 17, '2,2': 23, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 0, '1,3': 20, '2,1': 0, '2,2': 23, '3,1': 20},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [2, 1, 2, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [2, 4, 2, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [2, 0, 2]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [2, 0, 2]}
            }
        }
    ]
}
