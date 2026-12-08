# Dinfh-1p (D_infh1'): data/json/Dinfh-1p.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'class_space': 'rotation/Dinfh#/character_functions/class_space',
    'clebsch_gordan': {
        'corepresentations': ['A1g', 'A2g', 'Eg', 'A1u', 'A2u', 'Eu'],
        'group': "D_infh1'",
        'kind': 'family-law',
        'products': [
            {
                'a': {'corepresentation': 'A1g'},
                'b': {'corepresentation': 'A1g'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'A1g'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'A1g'},
                'b': {'corepresentation': 'A2g'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'A2g'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'A1g'},
                'b': {'corepresentation': 'Eg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eg', 'index': 'n'},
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
                'b': {'corepresentation': 'A1u'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'A1u'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'A1g'},
                'b': {'corepresentation': 'A2u'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'A2u'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'A1g'},
                'b': {'corepresentation': 'Eu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eu', 'index': 'n'},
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
                'b': {'corepresentation': 'A2g'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'A1g'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'A2g'},
                'b': {'corepresentation': 'Eg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eg', 'index': 'n'},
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
                'b': {'corepresentation': 'A1u'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'A2u'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'A2g'},
                'b': {'corepresentation': 'A2u'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'A1u'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'A2g'},
                'b': {'corepresentation': 'Eu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eu', 'index': 'n'},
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
                'b': {'corepresentation': 'Eg', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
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
                'a': {'corepresentation': 'Eg', 'index': 'm'},
                'b': {'corepresentation': 'Eg', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': {'corepresentation': 'A1g'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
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
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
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
                'a': {'corepresentation': 'Eg', 'index': 'm'},
                'b': {'corepresentation': 'Eg', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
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
                'a': {'corepresentation': 'Eg', 'index': 'm'},
                'b': {'corepresentation': 'A1u'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eu', 'index': 'm'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Eg', 'index': 'm'},
                'b': {'corepresentation': 'A2u'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eu', 'index': 'm'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Eg', 'index': 'm'},
                'b': {'corepresentation': 'Eu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eu', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eu', 'index': 'm+n'},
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
                'b': {'corepresentation': 'Eu', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': {'corepresentation': 'A1u'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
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
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eu', 'index': '2n'},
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
                'b': {'corepresentation': 'Eu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eu', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eu', 'index': 'm+n'},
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
                'b': {'corepresentation': 'A1u'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'A1g'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'A1u'},
                'b': {'corepresentation': 'A2u'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'A2g'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'A1u'},
                'b': {'corepresentation': 'Eu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eg', 'index': 'n'},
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
                'b': {'corepresentation': 'A2u'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'A1g'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'A2u'},
                'b': {'corepresentation': 'Eu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eg', 'index': 'n'},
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
                'a': {'corepresentation': 'Eu', 'index': 'm'},
                'b': {'corepresentation': 'Eu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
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
                'a': {'corepresentation': 'Eu', 'index': 'm'},
                'b': {'corepresentation': 'Eu', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': {'corepresentation': 'A1g'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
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
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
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
                'a': {'corepresentation': 'Eu', 'index': 'm'},
                'b': {'corepresentation': 'Eu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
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
            'e1, e2 and f1, f2: the bases of the two factors in the stored form (the rotation-diagonal basis of section 9, or the two irreps of a pair, section 37.2); |1>, |2>: the partners of the result, C = E/sqrt(N) (section 38)',
            'every block satisfies (D1(h) (x) D2(h)) C = C D(h) for h in H and (U1 (x) U2) C = C* U for the representative, U = N in case (a); its rows and coefficients are the same at every index pair of its condition',
            'the rule of section 38: in a square the exchange-symmetric copies first, then the antisymmetric ones; otherwise row order; at multiplicity 1 the first nonzero entry of column 1 has a positive real part or is i times a positive number (case a), or is positive (case c)',
            'A_1g (x) A_1g: A_1g |1> = e1 f1',
            'A_1g (x) A_2g: A_2g |1> = e1 f1',
            'A_1g (x) E_ng: E_ng |1> = e1 f1, |2> = e1 f2',
            'A_1g (x) A_1u: A_1u |1> = e1 f1',
            'A_1g (x) A_2u: A_2u |1> = e1 f1',
            'A_1g (x) E_nu: E_nu |1> = e1 f1, |2> = e1 f2',
            'A_2g (x) A_2g: A_1g |1> = e1 f1',
            'A_2g (x) E_ng: E_ng |1> = i e1 f1, |2> = -i e1 f2',
            'A_2g (x) A_1u: A_2u |1> = e1 f1',
            'A_2g (x) A_2u: A_1u |1> = e1 f1',
            'A_2g (x) E_nu: E_nu |1> = i e1 f1, |2> = -i e1 f2',
            'E_mg (x) E_ng, m > n: E_(m-n)g |1> = e1 f2, |2> = e2 f1; E_(m+n)g |1> = e1 f1, |2> = e2 f2',
            'E_mg (x) E_ng, m == n: A_1g |1> = (e1 f2 + e2 f1)/sqrt2; A_2g |1> = (i e1 f2 - i e2 f1)/sqrt2; E_2ng |1> = e1 f1, |2> = e2 f2',
            'E_mg (x) E_ng, m < n: E_(n-m)g |1> = e2 f1, |2> = e1 f2; E_(m+n)g |1> = e1 f1, |2> = e2 f2',
            'E_mg (x) A_1u: E_mu |1> = i e1 f1, |2> = -i e2 f1',
            'E_mg (x) A_2u: E_mu |1> = e1 f1, |2> = e2 f1',
            'E_mg (x) E_nu, m > n: E_(m-n)u |1> = e1 f2, |2> = e2 f1; E_(m+n)u |1> = e1 f1, |2> = e2 f2',
            'E_mg (x) E_nu, m == n: A_1u |1> = (i e1 f2 - i e2 f1)/sqrt2; A_2u |1> = (e1 f2 + e2 f1)/sqrt2; E_2nu |1> = e1 f1, |2> = e2 f2',
            'E_mg (x) E_nu, m < n: E_(n-m)u |1> = e2 f1, |2> = e1 f2; E_(m+n)u |1> = e1 f1, |2> = e2 f2',
            'A_1u (x) A_1u: A_1g |1> = e1 f1',
            'A_1u (x) A_2u: A_2g |1> = e1 f1',
            'A_1u (x) E_nu: E_ng |1> = i e1 f1, |2> = -i e1 f2',
            'A_2u (x) A_2u: A_1g |1> = e1 f1',
            'A_2u (x) E_nu: E_ng |1> = e1 f1, |2> = e1 f2',
            'E_mu (x) E_nu, m > n: E_(m-n)g |1> = e1 f2, |2> = e2 f1; E_(m+n)g |1> = e1 f1, |2> = e2 f2',
            'E_mu (x) E_nu, m == n: A_1g |1> = (e1 f2 + e2 f1)/sqrt2; A_2g |1> = (i e1 f2 - i e2 f1)/sqrt2; E_2ng |1> = e1 f1, |2> = e2 f2',
            'E_mu (x) E_nu, m < n: E_(n-m)g |1> = e2 f1, |2> = e1 f2; E_(m+n)g |1> = e1 f1, |2> = e2 f2'
        ]
    },
    'corepresentation_table': {
        'characters': [
            {
                'Cphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                },
                'c2p': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                },
                'iCphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                },
                'sv': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                }
            },
            {
                'Cphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                },
                'c2p': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(-1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                },
                'iCphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                },
                'sv': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(-1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                }
            },
            {
                'Cphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(2,1),
                            'harmonic': {'coefficient': 1, 'constant': 0, 'index_symbol': 'n'},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                },
                'c2p': {'f': 'trig', 'terms': [], 'var': 'phi'},
                'iCphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(2,1),
                            'harmonic': {'coefficient': 1, 'constant': 0, 'index_symbol': 'n'},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                },
                'sv': {'f': 'trig', 'terms': [], 'var': 'phi'}
            },
            {
                'Cphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                },
                'c2p': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                },
                'iCphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(-1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                },
                'sv': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(-1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                }
            },
            {
                'Cphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                },
                'c2p': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(-1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                },
                'iCphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(-1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                },
                'sv': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                }
            },
            {
                'Cphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(2,1),
                            'harmonic': {'coefficient': 1, 'constant': 0, 'index_symbol': 'n'},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                },
                'c2p': {'f': 'trig', 'terms': [], 'var': 'phi'},
                'iCphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(-2,1),
                            'harmonic': {'coefficient': 1, 'constant': 0, 'index_symbol': 'n'},
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                },
                'sv': {'f': 'trig', 'terms': [], 'var': 'phi'}
            }
        ],
        'classes': [
            {'component': 'Cphi', 't0': [0, 1], 't1': [1, 2]},
            {'component': 'c2p'},
            {'component': 'iCphi', 't0': [0, 1], 't1': [1, 2]},
            {'component': 'sv'}
        ],
        'rows': [['A1g'], ['A2g'], ['Eg'], ['A1u'], ['A2u'], ['Eu']]
    },
    'corepresentations': [
        {'N': {'diag': ['1'], 'form': 'diagonal'}, 'case': 'a', 'family': 'A1g'},
        {'N': {'diag': ['1'], 'form': 'diagonal'}, 'case': 'a', 'family': 'A2g'},
        {
            'N': {'antidiag': ['1', '1'], 'form': 'anti-diagonal'},
            'case': 'a',
            'family': 'Eg',
            'index': 'n'
        },
        {'N': {'diag': ['1'], 'form': 'diagonal'}, 'case': 'a', 'family': 'A1u'},
        {'N': {'diag': ['1'], 'form': 'diagonal'}, 'case': 'a', 'family': 'A2u'},
        {
            'N': {'antidiag': ['1', '1'], 'form': 'anti-diagonal'},
            'case': 'a',
            'family': 'Eu',
            'index': 'n'
        }
    ],
    'domain': 'continuous',
    'fusion': {
        'condition_grammar': ['always', 'm == n', 'm != n', 'm > n', 'm < n'],
        'corepresentations': ['A1g', 'A2g', 'Eg', 'A1u', 'A2u', 'Eu'],
        'index_grammar': ['m', 'n', 'm+n', 'm-n', 'n-m', '|m-n|', '2n'],
        'index_symbols': {'a': 'm', 'b': 'n', 'square': 'n'},
        'kind': 'family-law',
        'rules': [
            {
                'a': {'corepresentation': 'A1g'},
                'b': {'corepresentation': 'A1g'},
                'condition': 'always',
                'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A1g'},
                'b': {'corepresentation': 'A2g'},
                'condition': 'always',
                'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A1g'},
                'b': {'corepresentation': 'Eg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Eg', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A1g'},
                'b': {'corepresentation': 'A1u'},
                'condition': 'always',
                'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A1g'},
                'b': {'corepresentation': 'A2u'},
                'condition': 'always',
                'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A1g'},
                'b': {'corepresentation': 'Eu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Eu', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A2g'},
                'b': {'corepresentation': 'A2g'},
                'condition': 'always',
                'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A2g'},
                'b': {'corepresentation': 'Eg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Eg', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A2g'},
                'b': {'corepresentation': 'A1u'},
                'condition': 'always',
                'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A2g'},
                'b': {'corepresentation': 'A2u'},
                'condition': 'always',
                'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A2g'},
                'b': {'corepresentation': 'Eu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Eu', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'Eg', 'index': 'm'},
                'b': {'corepresentation': 'Eg', 'index': 'n'},
                'condition': 'm != n',
                'terms': [
                    {'corepresentation': 'Eg', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': 'Eg', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': 'Eg', 'index': 'm'},
                'b': {'corepresentation': 'Eg', 'index': 'n'},
                'condition': 'm == n',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'Eg', 'index': '2n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': 'Eg', 'index': 'm'},
                'b': {'corepresentation': 'A1u'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Eu', 'index': 'm', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'Eg', 'index': 'm'},
                'b': {'corepresentation': 'A2u'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Eu', 'index': 'm', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'Eg', 'index': 'm'},
                'b': {'corepresentation': 'Eu', 'index': 'n'},
                'condition': 'm != n',
                'terms': [
                    {'corepresentation': 'Eu', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': 'Eu', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': 'Eg', 'index': 'm'},
                'b': {'corepresentation': 'Eu', 'index': 'n'},
                'condition': 'm == n',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'Eu', 'index': '2n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': 'A1u'},
                'b': {'corepresentation': 'A1u'},
                'condition': 'always',
                'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A1u'},
                'b': {'corepresentation': 'A2u'},
                'condition': 'always',
                'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A1u'},
                'b': {'corepresentation': 'Eu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Eg', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A2u'},
                'b': {'corepresentation': 'A2u'},
                'condition': 'always',
                'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A2u'},
                'b': {'corepresentation': 'Eu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Eg', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'Eu', 'index': 'm'},
                'b': {'corepresentation': 'Eu', 'index': 'n'},
                'condition': 'm != n',
                'terms': [
                    {'corepresentation': 'Eg', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': 'Eg', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': 'Eu', 'index': 'm'},
                'b': {'corepresentation': 'Eu', 'index': 'n'},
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
        'G': 'rotation/Dinfh#',
        'abstract_type': 'O(2) x Z_2 x Z_2',
        'alternative_names': [{'source': 'ChenGuLiuWen2013', 'symbol': 'D_infh x Z_2^T'}],
        'centralizer': {
            'normalizer_index': {'reason': 'continuous-group', 'value': None},
            'symbol': "C_2h1'"
        },
        'gap_smallgroup_id': 'rotation/Dinfh#/group/gap_smallgroup_id',
        'hermann_mauguin': "inf/mm1'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/Dinf#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/Dinfh#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/Dinfh#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/Dinfh#'
            }
        },
        'magnetic_type': 'II',
        'normalizer': {'index': 1, 'symbol': "D_infh1'"},
        'preimage': 'magnetic-double/2Dinfh-1p#',
        'symbol': "D_infh1'",
        'symmetry_number': 'rotation/Dinfh#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/Dinfh#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'corepresentation': 'A1g',
                'dim': 1,
                'generator_degrees': [1],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            },
            {
                'case': 'a',
                'corepresentation': 'A2g',
                'dim': 1,
                'generator_degrees': [2],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'corepresentation': 'Eg',
                'dim': 2,
                'generator_degrees': [2],
                'hilbert_series': {'denominator': [2], 'numerator': [1]},
                'index': 'n'
            },
            {
                'case': 'a',
                'corepresentation': 'A1u',
                'dim': 1,
                'generator_degrees': [2],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'corepresentation': 'A2u',
                'dim': 1,
                'generator_degrees': [2],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'corepresentation': 'Eu',
                'dim': 2,
                'generator_degrees': [2],
                'hilbert_series': {'denominator': [2], 'numerator': [1]},
                'index': 'n'
            }
        ],
        'every_rank': {'electric': '1 for J even', 'electric-toroidal': '0'},
        'multipoles': [
            {'J': 0, 'kind': 'electric', 'multiplicity': 1},
            {'J': 1, 'kind': 'electric', 'multiplicity': 0},
            {'J': 2, 'kind': 'electric', 'multiplicity': 1},
            {'J': 3, 'kind': 'electric', 'multiplicity': 0},
            {'J': 4, 'kind': 'electric', 'multiplicity': 1},
            {'J': 0, 'kind': 'electric-toroidal', 'multiplicity': 0},
            {'J': 1, 'kind': 'electric-toroidal', 'multiplicity': 0},
            {'J': 2, 'kind': 'electric-toroidal', 'multiplicity': 0},
            {'J': 3, 'kind': 'electric-toroidal', 'multiplicity': 0},
            {'J': 4, 'kind': 'electric-toroidal', 'multiplicity': 0}
        ],
        'rings': {
            'axial_even': 'rotation/Dinf#/invariants',
            'axial_odd': 'rotation/Dinfh#/invariants',
            'polar_even': 'rotation/Dinfh#/invariants',
            'polar_odd': 'rotation/Dinfh#/invariants'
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
                {'a': 2, 'b': 3, 'count': 0},
                {'a': 2, 'b': 4, 'count': 10},
                {'a': 3, 'b': 1, 'count': 0},
                {'a': 3, 'b': 2, 'count': 0},
                {'a': 3, 'b': 3, 'count': 0},
                {'a': 4, 'b': 1, 'count': 0},
                {'a': 4, 'b': 2, 'count': 10},
                {'a': 5, 'b': 1, 'count': 0}
            ],
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': [
                {'a': 1, 'b': 1, 'basis': []},
                {'a': 1, 'b': 2, 'basis': []},
                {'a': 1, 'b': 3, 'basis': []},
                {'a': 2, 'b': 1, 'basis': []},
                'rotation/Dinfh#/invariants/vector_pairs/1/polynomials/4',
                {'a': 3, 'b': 1, 'basis': []}
            ]
        },
        'vector_pairs': [
            {
                'counts': 'rotation/Dinfh#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/Dinfh#/invariants/vector_pairs/0/polynomials'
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
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {'a': 1, 'b': 2, 'basis': []},
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/Dinfh#/invariants/vector_pairs/0/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/Dinfh#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/Dinfh#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/Dinfh#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/Dinfh#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/Dinfh#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/Dinfh#/invariants/vector_pairs/1/polynomials'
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
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {'a': 1, 'b': 2, 'basis': []},
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/Dinfh#/invariants/vector_pairs/1/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/Dinfh#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/Dinfh#/invariants/vector_pairs/2/polynomials'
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
                    'rotation/Dinfh#/invariants/vector_pairs/2/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/Dinfh#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/Dinfh#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'condition_grammar': ['always', 'J even', 'J odd', 'J < 2n', 'J >= 2n'],
        'families': [
            {
                'case': 'a',
                'family': 'A1g',
                'kramers': False,
                'rules': {
                    'electric': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [{'condition': 'always', 'count': 0}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            },
            {
                'case': 'a',
                'family': 'A2g',
                'kramers': False,
                'rules': {
                    'electric': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [{'condition': 'always', 'count': 0}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            },
            {
                'case': 'a',
                'family': 'Eg',
                'from': '1',
                'index': 'n',
                'kramers': True,
                'rules': {
                    'electric': [
                        {'condition': 'J even, J < 2n', 'count': 1},
                        {'condition': 'J even, J >= 2n', 'count': 2},
                        {'condition': 'J odd', 'count': 0}
                    ],
                    'electric-toroidal': [
                        {'condition': 'J even', 'count': 0},
                        {'condition': 'J odd, J < 2n', 'count': 0},
                        {'condition': 'J odd, J >= 2n', 'count': 1}
                    ],
                    'magnetic': [{'condition': 'J even', 'count': 0}, {'condition': 'J odd', 'count': 1}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            },
            {
                'case': 'a',
                'family': 'A1u',
                'kramers': False,
                'rules': {
                    'electric': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [{'condition': 'always', 'count': 0}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            },
            {
                'case': 'a',
                'family': 'A2u',
                'kramers': False,
                'rules': {
                    'electric': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [{'condition': 'always', 'count': 0}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            },
            {
                'case': 'a',
                'family': 'Eu',
                'from': '1',
                'index': 'n',
                'kramers': True,
                'rules': {
                    'electric': [
                        {'condition': 'J even, J < 2n', 'count': 1},
                        {'condition': 'J even, J >= 2n', 'count': 2},
                        {'condition': 'J odd', 'count': 0}
                    ],
                    'electric-toroidal': [
                        {'condition': 'J even', 'count': 0},
                        {'condition': 'J odd, J < 2n', 'count': 0},
                        {'condition': 'J odd, J >= 2n', 'count': 1}
                    ],
                    'magnetic': [{'condition': 'J even', 'count': 0}, {'condition': 'J odd', 'count': 1}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            }
        ],
        'file': 'data/level_couplings/Dinfh-1p.json.gz',
        'levels': [
            {
                'alias': 'Sigma_g^+',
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
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'Sigma_g^-',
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
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'Pi_g',
                'case': 'a',
                'dimension': 2,
                'index': '1',
                'kramers': True,
                'level': 'Eg',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '2', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1, 0, 1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'Delta_g',
                'case': 'a',
                'dimension': 2,
                'index': '2',
                'kramers': True,
                'level': 'Eg',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '4', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 4, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'Phi_g',
                'case': 'a',
                'dimension': 2,
                'index': '3',
                'kramers': True,
                'level': 'Eg',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '6', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 6, 'odd': 1},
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
                    'electric': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'index': '4',
                'kramers': True,
                'level': 'Eg',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '8', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 8, 'odd': 1},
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
                    'electric': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'Sigma_u^-',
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
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'Sigma_u^+',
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
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'Pi_u',
                'case': 'a',
                'dimension': 2,
                'index': '1',
                'kramers': True,
                'level': 'Eu',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '2', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1, 0, 1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'Delta_u',
                'case': 'a',
                'dimension': 2,
                'index': '2',
                'kramers': True,
                'level': 'Eu',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '4', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 4, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'Phi_u',
                'case': 'a',
                'dimension': 2,
                'index': '3',
                'kramers': True,
                'level': 'Eu',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '6', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 6, 'odd': 1},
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
                    'electric': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'index': '4',
                'kramers': True,
                'level': 'Eu',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '8', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 8, 'odd': 1},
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
                    'electric': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 2},
                        {'corepresentation': 'Eg', 'index': '1', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '2', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '1', 'multiplicity': 1}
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
                    'electric': {'count': [2, 0, 4, 0, 4]},
                    'electric-toroidal': {'count': [0, 1, 0, 2, 0]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [2, 0, 2]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 2]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 0, 1]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 3},
                        {'corepresentation': 'Eg', 'index': '1', 'multiplicity': 2},
                        {'corepresentation': 'Eg', 'index': '2', 'multiplicity': 2},
                        {'corepresentation': 'Eg', 'index': '3', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'index': '4', 'multiplicity': 1}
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
                    'electric': {'count': [3, 0, 7, 0, 9]},
                    'electric-toroidal': {'count': [0, 2, 0, 5, 0]},
                    'magnetic': {'count': [0, 4, 0, 6, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 3, 0, 4]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [3, 0, 4, 0, 2]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 2, 0, 3, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 4, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 0, 3, 0, 1]}
                }
            }
        ],
        'symbols': {'index': 'n', 'rank': 'J'}
    },
    'schema': 'point-group-atlas/magnetic/group-continuous/1',
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            [{'corepresentation': 'A1g', 'multiplicity': 1}],
            [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 1, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 2, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 2, 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 3, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 2, 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 3, 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 4, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 2, 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 3, 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 4, 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 5, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 2, 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 3, 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 4, 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 5, 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': 6, 'multiplicity': 1}
            ]
        ],
        'rule': "D^(J,p) | D_infh1' = [A_1x if J even else A_2x] + sum_{n=1..J} E_nx,  x = g if p=+1 else u",
        'u': [
            [{'corepresentation': 'A1u', 'multiplicity': 1}],
            [
                {'corepresentation': 'A2u', 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 1, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A1u', 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 2, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A2u', 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 2, 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 3, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A1u', 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 2, 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 3, 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 4, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A2u', 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 2, 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 3, 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 4, 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 5, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A1u', 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 2, 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 3, 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 4, 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 5, 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': 6, 'multiplicity': 1}
            ]
        ]
    },
    'subduction_o3': 'rotation/Dinfh#/subduction_o3',
    'subgroup_classes': {
        'classes': 'rotation/Dinfh#/subduction_subgroups',
        'continuous': [
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'rotation/Cinf#',
                'symbol': 'C_inf'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Cinf-1p#',
                'symbol': "C_inf1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'rotation/Cinfh#',
                'symbol': 'C_infh'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Cinfh-1p#',
                'symbol': "C_infh1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Cinfh-Cinf#',
                'symbol': 'C_infh(C_inf)'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': 1,
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'rotation/Cinfv#',
                'symbol': 'C_infv'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': 1,
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Cinfv-1p#',
                'symbol': "C_infv1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': 1,
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Cinfv-Cinf#',
                'symbol': 'C_infv(C_inf)'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': 1,
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'rotation/Dinf#',
                'symbol': 'D_inf'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': 1,
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Dinf-1p#',
                'symbol': "D_inf1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': 1,
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Dinf-Cinf#',
                'symbol': 'D_inf(C_inf)'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': 1,
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'rotation/Dinfh#',
                'symbol': 'D_infh'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': 1,
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Dinfh-Dinf#',
                'symbol': 'D_infh(D_inf)'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': 1,
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Dinfh-Cinfh#',
                'symbol': 'D_infh(C_infh)'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': 1,
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Dinfh-Cinfv#',
                'symbol': 'D_infh(C_infv)'
            }
        ],
        'edges': [
            {'lower': 'Cinf', 'upper': 'Cinf-1p'},
            {'lower': 'Cinf', 'upper': 'Cinfh'},
            {'lower': 'Cinf-1p', 'upper': 'Cinfh-1p'},
            {'lower': 'Cinfh', 'upper': 'Cinfh-1p'},
            {'lower': 'Cinfh-Cinf', 'upper': 'Cinfh-1p'},
            {'lower': 'Cinf', 'upper': 'Cinfh-Cinf'},
            {'lower': 'Cinf', 'upper': 'Cinfv'},
            {'lower': 'Cinf-1p', 'upper': 'Cinfv-1p'},
            {'lower': 'Cinfv', 'upper': 'Cinfv-1p'},
            {'lower': 'Cinfv-Cinf', 'upper': 'Cinfv-1p'},
            {'lower': 'Cinf', 'upper': 'Cinfv-Cinf'},
            {'lower': 'Cinf', 'upper': 'Dinf'},
            {'lower': 'Cinf-1p', 'upper': 'Dinf-1p'},
            {'lower': 'Dinf', 'upper': 'Dinf-1p'},
            {'lower': 'Dinf-Cinf', 'upper': 'Dinf-1p'},
            {'lower': 'Cinf', 'upper': 'Dinf-Cinf'},
            {'lower': 'Cinfh', 'upper': 'Dinfh'},
            {'lower': 'Cinfv', 'upper': 'Dinfh'},
            {'lower': 'Dinf', 'upper': 'Dinfh'},
            {'lower': 'Cinfh-Cinf', 'upper': 'Dinfh-Dinf'},
            {'lower': 'Cinfv-Cinf', 'upper': 'Dinfh-Dinf'},
            {'lower': 'Dinf', 'upper': 'Dinfh-Dinf'},
            {'lower': 'Cinfh', 'upper': 'Dinfh-Cinfh'},
            {'lower': 'Cinfv-Cinf', 'upper': 'Dinfh-Cinfh'},
            {'lower': 'Dinf-Cinf', 'upper': 'Dinfh-Cinfh'},
            {'lower': 'Cinfh-Cinf', 'upper': 'Dinfh-Cinfv'},
            {'lower': 'Cinfv', 'upper': 'Dinfh-Cinfv'},
            {'lower': 'Dinf-Cinf', 'upper': 'Dinfh-Cinfv'},
            {'lower': 'Cinfh-1p', 'upper': 'Dinfh-1p'},
            {'lower': 'Cinfv-1p', 'upper': 'Dinfh-1p'},
            {'lower': 'Dinf-1p', 'upper': 'Dinfh-1p'},
            {'lower': 'Dinfh', 'upper': 'Dinfh-1p'},
            {'lower': 'Dinfh-Dinf', 'upper': 'Dinfh-1p'},
            {'lower': 'Dinfh-Cinfh', 'upper': 'Dinfh-1p'},
            {'lower': 'Dinfh-Cinfv', 'upper': 'Dinfh-1p'}
        ],
        'finite': [
            {
                'centralizer': "D_infh1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 1,
                'record': 'rotation/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': "D_infh1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 2,
                'record': 'magnetic/C1-1p#',
                'symbol': "C_11'"
            },
            {
                'centralizer': "D_infh1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 2,
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': "D_infh1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'magnetic/C2-1p#',
                'symbol': "C_21'"
            },
            {
                'centralizer': "D_infh1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'Cn'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 2,
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 3, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 3,
                'record': 'rotation/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 3, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 6,
                'record': 'magnetic/C3-1p#',
                'symbol': "C_31'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 4, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'rotation/C4#',
                'symbol': 'C_4'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 4, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'magnetic/C4-1p#',
                'symbol': "C_41'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 4, 'family': 'Cn'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'magnetic/C4-C2#',
                'symbol': 'C_4(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 5, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 5,
                'record': 'rotation/C5#',
                'symbol': 'C_5'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 5, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 10,
                'record': 'magnetic/C5-1p#',
                'symbol': "C_51'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 6, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 6,
                'record': 'rotation/C6#',
                'symbol': 'C_6'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 6, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'magnetic/C6-1p#',
                'symbol': "C_61'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 6, 'family': 'Cn'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 6,
                'record': 'magnetic/C6-C3#',
                'symbol': 'C_6(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 7, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 7,
                'record': 'rotation/C7#',
                'symbol': 'C_7'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 7, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 14,
                'record': 'magnetic/C7-1p#',
                'symbol': "C_71'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 8, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'rotation/C8#',
                'symbol': 'C_8'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 8, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 16,
                'record': 'magnetic/C8-1p#',
                'symbol': "C_81'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 8, 'family': 'Cn'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'magnetic/C8-C4#',
                'symbol': 'C_8(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 9, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 9,
                'record': 'rotation/C9#',
                'symbol': 'C_9'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 9, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 18,
                'record': 'magnetic/C9-1p#',
                'symbol': "C_91'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 10, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 10,
                'record': 'rotation/C10#',
                'symbol': 'C_10'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 10, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 20,
                'record': 'magnetic/C10-1p#',
                'symbol': "C_101'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 10, 'family': 'Cn'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 10,
                'record': 'magnetic/C10-C5#',
                'symbol': 'C_10(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 11, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 11,
                'record': 'rotation/C11#',
                'symbol': 'C_11'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 11, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 22,
                'record': 'magnetic/C11-1p#',
                'symbol': "C_111'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 12, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'rotation/C12#',
                'symbol': 'C_12'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 12, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 24,
                'record': 'magnetic/C12-1p#',
                'symbol': "C_121'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 12, 'family': 'Cn'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'magnetic/C12-C6#',
                'symbol': 'C_12(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': "D_infh1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 2,
                'record': 'rotation/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': "D_infh1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'magnetic/S2-1p#',
                'symbol': "S_21'"
            },
            {
                'centralizer': "D_infh1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 2,
                'record': 'magnetic/S2-C1#',
                'symbol': 'S_2(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'rotation/S4#',
                'symbol': 'S_4'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'magnetic/S4-1p#',
                'symbol': "S_41'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'magnetic/S4-C2#',
                'symbol': 'S_4(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 3, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 6,
                'record': 'rotation/S6#',
                'symbol': 'S_6'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 3, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'magnetic/S6-1p#',
                'symbol': "S_61'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 3, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 6,
                'record': 'magnetic/S6-C3#',
                'symbol': 'S_6(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 4, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'rotation/S8#',
                'symbol': 'S_8'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 4, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 16,
                'record': 'magnetic/S8-1p#',
                'symbol': "S_81'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 4, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'magnetic/S8-C4#',
                'symbol': 'S_8(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 5, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 10,
                'record': 'rotation/S10#',
                'symbol': 'S_10'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 5, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 20,
                'record': 'magnetic/S10-1p#',
                'symbol': "S_101'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 5, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 10,
                'record': 'magnetic/S10-C5#',
                'symbol': 'S_10(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 6, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'rotation/S12#',
                'symbol': 'S_12'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 6, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 24,
                'record': 'magnetic/S12-1p#',
                'symbol': "S_121'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 6, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'magnetic/S12-C6#',
                'symbol': 'S_12(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 7, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 14,
                'record': 'rotation/S14#',
                'symbol': 'S_14'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 7, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 28,
                'record': 'magnetic/S14-1p#',
                'symbol': "S_141'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 7, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 14,
                'record': 'magnetic/S14-C7#',
                'symbol': 'S_14(C_7)',
                'unitary': {'N': 7, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 8, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 16,
                'record': 'rotation/S16#',
                'symbol': 'S_16'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 8, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 32,
                'record': 'magnetic/S16-1p#',
                'symbol': "S_161'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 8, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 16,
                'record': 'magnetic/S16-C8#',
                'symbol': 'S_16(C_8)',
                'unitary': {'N': 8, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 9, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 18,
                'record': 'rotation/S18#',
                'symbol': 'S_18'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 9, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 36,
                'record': 'magnetic/S18-1p#',
                'symbol': "S_181'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 9, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 18,
                'record': 'magnetic/S18-C9#',
                'symbol': 'S_18(C_9)',
                'unitary': {'N': 9, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 10, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 20,
                'record': 'rotation/S20#',
                'symbol': 'S_20'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 10, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 40,
                'record': 'magnetic/S20-1p#',
                'symbol': "S_201'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 10, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 20,
                'record': 'magnetic/S20-C10#',
                'symbol': 'S_20(C_10)',
                'unitary': {'N': 10, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 11, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 22,
                'record': 'rotation/S22#',
                'symbol': 'S_22'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 11, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 44,
                'record': 'magnetic/S22-1p#',
                'symbol': "S_221'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 11, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 22,
                'record': 'magnetic/S22-C11#',
                'symbol': 'S_22(C_11)',
                'unitary': {'N': 11, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 12, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 24,
                'record': 'rotation/S24#',
                'symbol': 'S_24'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 12, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 48,
                'record': 'magnetic/S24-1p#',
                'symbol': "S_241'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 12, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 24,
                'record': 'magnetic/S24-C12#',
                'symbol': 'S_24(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            },
            {
                'centralizer': "D_infh1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 2,
                'record': 'rotation/C1h#',
                'symbol': 'C_1h'
            },
            {
                'centralizer': "D_infh1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'magnetic/C1h-1p#',
                'symbol': "C_1h1'"
            },
            {
                'centralizer': "D_infh1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 2,
                'record': 'magnetic/C1h-C1#',
                'symbol': 'C_1h(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': "D_infh1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'rotation/C2h#',
                'symbol': 'C_2h'
            },
            {
                'centralizer': "D_infh1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'magnetic/C2h-1p#',
                'symbol': "C_2h1'"
            },
            {
                'centralizer': "D_infh1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': "D_infh1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'magnetic/C2h-C1v#',
                'symbol': 'C_2h(C_1h)',
                'unitary': {'N': 1, 'family': 'Cnh'}
            },
            {
                'centralizer': "D_infh1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'N': 1, 'family': 'S2n'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 3, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 6,
                'record': 'rotation/C3h#',
                'symbol': 'C_3h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 3, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'magnetic/C3h-1p#',
                'symbol': "C_3h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 3, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 6,
                'record': 'magnetic/C3h-C3#',
                'symbol': 'C_3h(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 4, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'rotation/C4h#',
                'symbol': 'C_4h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 4, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 16,
                'record': 'magnetic/C4h-1p#',
                'symbol': "C_4h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 4, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'magnetic/C4h-C4#',
                'symbol': 'C_4h(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 4, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'magnetic/C4h-C2h#',
                'symbol': 'C_4h(C_2h)',
                'unitary': {'N': 2, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 4, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'magnetic/C4h-S4#',
                'symbol': 'C_4h(S_4)',
                'unitary': {'N': 2, 'family': 'S2n'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 5, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 10,
                'record': 'rotation/C5h#',
                'symbol': 'C_5h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 5, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 20,
                'record': 'magnetic/C5h-1p#',
                'symbol': "C_5h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 5, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 10,
                'record': 'magnetic/C5h-C5#',
                'symbol': 'C_5h(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 6, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'rotation/C6h#',
                'symbol': 'C_6h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 6, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 24,
                'record': 'magnetic/C6h-1p#',
                'symbol': "C_6h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 6, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'magnetic/C6h-C6#',
                'symbol': 'C_6h(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 6, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'magnetic/C6h-C3h#',
                'symbol': 'C_6h(C_3h)',
                'unitary': {'N': 3, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 6, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'magnetic/C6h-S6#',
                'symbol': 'C_6h(S_6)',
                'unitary': {'N': 3, 'family': 'S2n'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 7, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 14,
                'record': 'rotation/C7h#',
                'symbol': 'C_7h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 7, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 28,
                'record': 'magnetic/C7h-1p#',
                'symbol': "C_7h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 7, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 14,
                'record': 'magnetic/C7h-C7#',
                'symbol': 'C_7h(C_7)',
                'unitary': {'N': 7, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 8, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 16,
                'record': 'rotation/C8h#',
                'symbol': 'C_8h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 8, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 32,
                'record': 'magnetic/C8h-1p#',
                'symbol': "C_8h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 8, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 16,
                'record': 'magnetic/C8h-C8#',
                'symbol': 'C_8h(C_8)',
                'unitary': {'N': 8, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 8, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 16,
                'record': 'magnetic/C8h-C4h#',
                'symbol': 'C_8h(C_4h)',
                'unitary': {'N': 4, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 8, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 16,
                'record': 'magnetic/C8h-S8#',
                'symbol': 'C_8h(S_8)',
                'unitary': {'N': 4, 'family': 'S2n'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 9, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 18,
                'record': 'rotation/C9h#',
                'symbol': 'C_9h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 9, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 36,
                'record': 'magnetic/C9h-1p#',
                'symbol': "C_9h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 9, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 18,
                'record': 'magnetic/C9h-C9#',
                'symbol': 'C_9h(C_9)',
                'unitary': {'N': 9, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 10, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 20,
                'record': 'rotation/C10h#',
                'symbol': 'C_10h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 10, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 40,
                'record': 'magnetic/C10h-1p#',
                'symbol': "C_10h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 10, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 20,
                'record': 'magnetic/C10h-C10#',
                'symbol': 'C_10h(C_10)',
                'unitary': {'N': 10, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 10, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 20,
                'record': 'magnetic/C10h-C5h#',
                'symbol': 'C_10h(C_5h)',
                'unitary': {'N': 5, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 10, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 20,
                'record': 'magnetic/C10h-S10#',
                'symbol': 'C_10h(S_10)',
                'unitary': {'N': 5, 'family': 'S2n'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 11, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 22,
                'record': 'rotation/C11h#',
                'symbol': 'C_11h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 11, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 44,
                'record': 'magnetic/C11h-1p#',
                'symbol': "C_11h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 11, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 22,
                'record': 'magnetic/C11h-C11#',
                'symbol': 'C_11h(C_11)',
                'unitary': {'N': 11, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 12, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 24,
                'record': 'rotation/C12h#',
                'symbol': 'C_12h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 12, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 48,
                'record': 'magnetic/C12h-1p#',
                'symbol': "C_12h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 12, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 24,
                'record': 'magnetic/C12h-C12#',
                'symbol': 'C_12h(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 12, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 24,
                'record': 'magnetic/C12h-C6h#',
                'symbol': 'C_12h(C_6h)',
                'unitary': {'N': 6, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 12, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "D_infh1'",
                'order': 24,
                'record': 'magnetic/C12h-S12#',
                'symbol': 'C_12h(S_12)',
                'unitary': {'N': 6, 'family': 'S2n'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 2,
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'N': 1, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 6,
                'record': 'rotation/C3v#',
                'symbol': 'C_3v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/C3v-1p#',
                'symbol': "C_3v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 6,
                'record': 'magnetic/C3v-C3#',
                'symbol': 'C_3v(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 8,
                'record': 'rotation/C4v#',
                'symbol': 'C_4v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/C4v-1p#',
                'symbol': "C_4v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 8,
                'record': 'magnetic/C4v-C4#',
                'symbol': 'C_4v(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'magnetic/C4v-C2v#',
                'symbol': 'C_4v(C_2v)',
                'unitary': {'N': 2, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 10,
                'record': 'rotation/C5v#',
                'symbol': 'C_5v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/C5v-1p#',
                'symbol': "C_5v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 10,
                'record': 'magnetic/C5v-C5#',
                'symbol': 'C_5v(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 12,
                'record': 'rotation/C6v#',
                'symbol': 'C_6v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/C6v-1p#',
                'symbol': "C_6v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 12,
                'record': 'magnetic/C6v-C6#',
                'symbol': 'C_6v(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/C6v-C3v#',
                'symbol': 'C_6v(C_3v)',
                'unitary': {'N': 3, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 14,
                'record': 'rotation/C7v#',
                'symbol': 'C_7v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'magnetic/C7v-1p#',
                'symbol': "C_7v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 14,
                'record': 'magnetic/C7v-C7#',
                'symbol': 'C_7v(C_7)',
                'unitary': {'N': 7, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 16,
                'record': 'rotation/C8v#',
                'symbol': 'C_8v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'magnetic/C8v-1p#',
                'symbol': "C_8v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 16,
                'record': 'magnetic/C8v-C8#',
                'symbol': 'C_8v(C_8)',
                'unitary': {'N': 8, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/C8v-C4v#',
                'symbol': 'C_8v(C_4v)',
                'unitary': {'N': 4, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 18,
                'record': 'rotation/C9v#',
                'symbol': 'C_9v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'magnetic/C9v-1p#',
                'symbol': "C_9v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 18,
                'record': 'magnetic/C9v-C9#',
                'symbol': 'C_9v(C_9)',
                'unitary': {'N': 9, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 20,
                'record': 'rotation/C10v#',
                'symbol': 'C_10v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'magnetic/C10v-1p#',
                'symbol': "C_10v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 20,
                'record': 'magnetic/C10v-C10#',
                'symbol': 'C_10v(C_10)',
                'unitary': {'N': 10, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/C10v-C5v#',
                'symbol': 'C_10v(C_5v)',
                'unitary': {'N': 5, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 22,
                'record': 'rotation/C11v#',
                'symbol': 'C_11v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'magnetic/C11v-1p#',
                'symbol': "C_11v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 22,
                'record': 'magnetic/C11v-C11#',
                'symbol': 'C_11v(C_11)',
                'unitary': {'N': 11, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 24,
                'record': 'rotation/C12v#',
                'symbol': 'C_12v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'magnetic/C12v-1p#',
                'symbol': "C_12v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 24,
                'record': 'magnetic/C12v-C12#',
                'symbol': 'C_12v(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/C12v-C6v#',
                'symbol': 'C_12v(C_6v)',
                'unitary': {'N': 6, 'family': 'Cnv'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 2,
                'record': 'rotation/D1#',
                'symbol': 'D_1'
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 4,
                'record': 'magnetic/D1-1p#',
                'symbol': "D_11'"
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 2,
                'record': 'magnetic/D1-C1#',
                'symbol': 'D_1(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 4,
                'record': 'rotation/D2#',
                'symbol': 'D_2'
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'magnetic/D2-1p#',
                'symbol': "D_21'"
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 4,
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 4,
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(D_1)',
                'unitary': {'N': 1, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 6,
                'record': 'rotation/D3#',
                'symbol': 'D_3'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/D3-1p#',
                'symbol': "D_31'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 6,
                'record': 'magnetic/D3-C3#',
                'symbol': 'D_3(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 8,
                'record': 'rotation/D4#',
                'symbol': 'D_4'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/D4-1p#',
                'symbol': "D_41'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 8,
                'record': 'magnetic/D4-C4#',
                'symbol': 'D_4(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'magnetic/D4-D2#',
                'symbol': 'D_4(D_2)',
                'unitary': {'N': 2, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 10,
                'record': 'rotation/D5#',
                'symbol': 'D_5'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/D5-1p#',
                'symbol': "D_51'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 10,
                'record': 'magnetic/D5-C5#',
                'symbol': 'D_5(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 12,
                'record': 'rotation/D6#',
                'symbol': 'D_6'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/D6-1p#',
                'symbol': "D_61'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 12,
                'record': 'magnetic/D6-C6#',
                'symbol': 'D_6(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/D6-D3#',
                'symbol': 'D_6(D_3)',
                'unitary': {'N': 3, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 14,
                'record': 'rotation/D7#',
                'symbol': 'D_7'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'magnetic/D7-1p#',
                'symbol': "D_71'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 14,
                'record': 'magnetic/D7-C7#',
                'symbol': 'D_7(C_7)',
                'unitary': {'N': 7, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 16,
                'record': 'rotation/D8#',
                'symbol': 'D_8'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'magnetic/D8-1p#',
                'symbol': "D_81'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 16,
                'record': 'magnetic/D8-C8#',
                'symbol': 'D_8(C_8)',
                'unitary': {'N': 8, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/D8-D4#',
                'symbol': 'D_8(D_4)',
                'unitary': {'N': 4, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 18,
                'record': 'rotation/D9#',
                'symbol': 'D_9'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'magnetic/D9-1p#',
                'symbol': "D_91'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 18,
                'record': 'magnetic/D9-C9#',
                'symbol': 'D_9(C_9)',
                'unitary': {'N': 9, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 20,
                'record': 'rotation/D10#',
                'symbol': 'D_10'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'magnetic/D10-1p#',
                'symbol': "D_101'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 20,
                'record': 'magnetic/D10-C10#',
                'symbol': 'D_10(C_10)',
                'unitary': {'N': 10, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/D10-D5#',
                'symbol': 'D_10(D_5)',
                'unitary': {'N': 5, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 22,
                'record': 'rotation/D11#',
                'symbol': 'D_11'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'magnetic/D11-1p#',
                'symbol': "D_111'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 22,
                'record': 'magnetic/D11-C11#',
                'symbol': 'D_11(C_11)',
                'unitary': {'N': 11, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 24,
                'record': 'rotation/D12#',
                'symbol': 'D_12'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'magnetic/D12-1p#',
                'symbol': "D_121'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 24,
                'record': 'magnetic/D12-C12#',
                'symbol': 'D_12(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/D12-D6#',
                'symbol': 'D_12(D_6)',
                'unitary': {'N': 6, 'family': 'Dn'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 4,
                'record': 'rotation/D1h#',
                'symbol': 'D_1h'
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 8,
                'record': 'magnetic/D1h-1p#',
                'symbol': "D_1h1'"
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 4,
                'record': 'magnetic/D1h-C2#',
                'symbol': 'D_1h(D_1)',
                'unitary': {'N': 1, 'family': 'Dn'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 4,
                'record': 'magnetic/D1h-C1v#',
                'symbol': 'D_1h(C_1h)',
                'unitary': {'N': 1, 'family': 'Cnh'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 4,
                'record': 'magnetic/D1h-C1v#',
                'symbol': 'D_1h(C_1v)',
                'unitary': {'N': 1, 'family': 'Cnv'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'rotation/D2h#',
                'symbol': 'D_2h'
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 16,
                'record': 'magnetic/D2h-1p#',
                'symbol': "D_2h1'"
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'magnetic/D2h-D2#',
                'symbol': 'D_2h(D_2)',
                'unitary': {'N': 2, 'family': 'Dn'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'N': 2, 'family': 'Cnh'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'magnetic/D2h-C2v#',
                'symbol': 'D_2h(C_2v)',
                'unitary': {'N': 2, 'family': 'Cnv'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 8,
                'record': 'magnetic/D2h-C2v#',
                'symbol': 'D_2h(D_1h)',
                'unitary': {'N': 1, 'family': 'Dnh'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 8,
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(D_1d)',
                'unitary': {'N': 1, 'family': 'Dnd'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'rotation/D3h#',
                'symbol': 'D_3h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 24,
                'record': 'magnetic/D3h-1p#',
                'symbol': "D_3h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/D3h-D3#',
                'symbol': 'D_3h(D_3)',
                'unitary': {'N': 3, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/D3h-C3h#',
                'symbol': 'D_3h(C_3h)',
                'unitary': {'N': 3, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/D3h-C3v#',
                'symbol': 'D_3h(C_3v)',
                'unitary': {'N': 3, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'rotation/D4h#',
                'symbol': 'D_4h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 32,
                'record': 'magnetic/D4h-1p#',
                'symbol': "D_4h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/D4h-D4#',
                'symbol': 'D_4h(D_4)',
                'unitary': {'N': 4, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/D4h-C4h#',
                'symbol': 'D_4h(C_4h)',
                'unitary': {'N': 4, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/D4h-C4v#',
                'symbol': 'D_4h(C_4v)',
                'unitary': {'N': 4, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 16,
                'record': 'magnetic/D4h-D2h#',
                'symbol': 'D_4h(D_2h)',
                'unitary': {'N': 2, 'family': 'Dnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 16,
                'record': 'magnetic/D4h-D2d#',
                'symbol': 'D_4h(D_2d)',
                'unitary': {'N': 2, 'family': 'Dnd'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'rotation/D5h#',
                'symbol': 'D_5h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 40,
                'record': 'magnetic/D5h-1p#',
                'symbol': "D_5h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/D5h-D5#',
                'symbol': 'D_5h(D_5)',
                'unitary': {'N': 5, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/D5h-C5h#',
                'symbol': 'D_5h(C_5h)',
                'unitary': {'N': 5, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/D5h-C5v#',
                'symbol': 'D_5h(C_5v)',
                'unitary': {'N': 5, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'rotation/D6h#',
                'symbol': 'D_6h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 48,
                'record': 'magnetic/D6h-1p#',
                'symbol': "D_6h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/D6h-D6#',
                'symbol': 'D_6h(D_6)',
                'unitary': {'N': 6, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/D6h-C6h#',
                'symbol': 'D_6h(C_6h)',
                'unitary': {'N': 6, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/D6h-C6v#',
                'symbol': 'D_6h(C_6v)',
                'unitary': {'N': 6, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 24,
                'record': 'magnetic/D6h-D3h#',
                'symbol': 'D_6h(D_3h)',
                'unitary': {'N': 3, 'family': 'Dnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 24,
                'record': 'magnetic/D6h-D3d#',
                'symbol': 'D_6h(D_3d)',
                'unitary': {'N': 3, 'family': 'Dnd'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'rotation/D7h#',
                'symbol': 'D_7h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 56,
                'record': 'magnetic/D7h-1p#',
                'symbol': "D_7h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'magnetic/D7h-D7#',
                'symbol': 'D_7h(D_7)',
                'unitary': {'N': 7, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'magnetic/D7h-C7h#',
                'symbol': 'D_7h(C_7h)',
                'unitary': {'N': 7, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'magnetic/D7h-C7v#',
                'symbol': 'D_7h(C_7v)',
                'unitary': {'N': 7, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'rotation/D8h#',
                'symbol': 'D_8h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 64,
                'record': 'magnetic/D8h-1p#',
                'symbol': "D_8h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'magnetic/D8h-D8#',
                'symbol': 'D_8h(D_8)',
                'unitary': {'N': 8, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'magnetic/D8h-C8h#',
                'symbol': 'D_8h(C_8h)',
                'unitary': {'N': 8, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'magnetic/D8h-C8v#',
                'symbol': 'D_8h(C_8v)',
                'unitary': {'N': 8, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 32,
                'record': 'magnetic/D8h-D4h#',
                'symbol': 'D_8h(D_4h)',
                'unitary': {'N': 4, 'family': 'Dnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 32,
                'record': 'magnetic/D8h-D4d#',
                'symbol': 'D_8h(D_4d)',
                'unitary': {'N': 4, 'family': 'Dnd'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'rotation/D9h#',
                'symbol': 'D_9h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 72,
                'record': 'magnetic/D9h-1p#',
                'symbol': "D_9h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'magnetic/D9h-D9#',
                'symbol': 'D_9h(D_9)',
                'unitary': {'N': 9, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'magnetic/D9h-C9h#',
                'symbol': 'D_9h(C_9h)',
                'unitary': {'N': 9, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'magnetic/D9h-C9v#',
                'symbol': 'D_9h(C_9v)',
                'unitary': {'N': 9, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'rotation/D10h#',
                'symbol': 'D_10h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 80,
                'record': 'magnetic/D10h-1p#',
                'symbol': "D_10h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'magnetic/D10h-D10#',
                'symbol': 'D_10h(D_10)',
                'unitary': {'N': 10, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'magnetic/D10h-C10h#',
                'symbol': 'D_10h(C_10h)',
                'unitary': {'N': 10, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'magnetic/D10h-C10v#',
                'symbol': 'D_10h(C_10v)',
                'unitary': {'N': 10, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 40,
                'record': 'magnetic/D10h-D5h#',
                'symbol': 'D_10h(D_5h)',
                'unitary': {'N': 5, 'family': 'Dnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 40,
                'record': 'magnetic/D10h-D5d#',
                'symbol': 'D_10h(D_5d)',
                'unitary': {'N': 5, 'family': 'Dnd'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'rotation/D11h#',
                'symbol': 'D_11h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 88,
                'record': 'magnetic/D11h-1p#',
                'symbol': "D_11h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'magnetic/D11h-D11#',
                'symbol': 'D_11h(D_11)',
                'unitary': {'N': 11, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'magnetic/D11h-C11h#',
                'symbol': 'D_11h(C_11h)',
                'unitary': {'N': 11, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'magnetic/D11h-C11v#',
                'symbol': 'D_11h(C_11v)',
                'unitary': {'N': 11, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'rotation/D12h#',
                'symbol': 'D_12h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 96,
                'record': 'magnetic/D12h-1p#',
                'symbol': "D_12h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'magnetic/D12h-D12#',
                'symbol': 'D_12h(D_12)',
                'unitary': {'N': 12, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'magnetic/D12h-C12h#',
                'symbol': 'D_12h(C_12h)',
                'unitary': {'N': 12, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'magnetic/D12h-C12v#',
                'symbol': 'D_12h(C_12v)',
                'unitary': {'N': 12, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 48,
                'record': 'magnetic/D12h-D6h#',
                'symbol': 'D_12h(D_6h)',
                'unitary': {'N': 6, 'family': 'Dnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 48,
                'record': 'magnetic/D12h-D6d#',
                'symbol': 'D_12h(D_6d)',
                'unitary': {'N': 6, 'family': 'Dnd'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 4,
                'record': 'rotation/D1d#',
                'symbol': 'D_1d'
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 8,
                'record': 'magnetic/D1d-1p#',
                'symbol': "D_1d1'"
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 4,
                'record': 'magnetic/D1d-C2#',
                'symbol': 'D_1d(D_1)',
                'unitary': {'N': 1, 'family': 'Dn'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 4,
                'record': 'magnetic/D1d-S2#',
                'symbol': 'D_1d(S_2)',
                'unitary': {'N': 1, 'family': 'S2n'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 4,
                'record': 'magnetic/D1d-C1v#',
                'symbol': 'D_1d(C_1v)',
                'unitary': {'N': 1, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'rotation/D2d#',
                'symbol': 'D_2d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 16,
                'record': 'magnetic/D2d-1p#',
                'symbol': "D_2d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'magnetic/D2d-D2#',
                'symbol': 'D_2d(D_2)',
                'unitary': {'N': 2, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'magnetic/D2d-S4#',
                'symbol': 'D_2d(S_4)',
                'unitary': {'N': 2, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'magnetic/D2d-C2v#',
                'symbol': 'D_2d(C_2v)',
                'unitary': {'N': 2, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'rotation/D3d#',
                'symbol': 'D_3d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 24,
                'record': 'magnetic/D3d-1p#',
                'symbol': "D_3d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/D3d-D3#',
                'symbol': 'D_3d(D_3)',
                'unitary': {'N': 3, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/D3d-S6#',
                'symbol': 'D_3d(S_6)',
                'unitary': {'N': 3, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/D3d-C3v#',
                'symbol': 'D_3d(C_3v)',
                'unitary': {'N': 3, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'rotation/D4d#',
                'symbol': 'D_4d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 32,
                'record': 'magnetic/D4d-1p#',
                'symbol': "D_4d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/D4d-D4#',
                'symbol': 'D_4d(D_4)',
                'unitary': {'N': 4, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/D4d-S8#',
                'symbol': 'D_4d(S_8)',
                'unitary': {'N': 4, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/D4d-C4v#',
                'symbol': 'D_4d(C_4v)',
                'unitary': {'N': 4, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'rotation/D5d#',
                'symbol': 'D_5d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 40,
                'record': 'magnetic/D5d-1p#',
                'symbol': "D_5d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/D5d-D5#',
                'symbol': 'D_5d(D_5)',
                'unitary': {'N': 5, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/D5d-S10#',
                'symbol': 'D_5d(S_10)',
                'unitary': {'N': 5, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/D5d-C5v#',
                'symbol': 'D_5d(C_5v)',
                'unitary': {'N': 5, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'rotation/D6d#',
                'symbol': 'D_6d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 48,
                'record': 'magnetic/D6d-1p#',
                'symbol': "D_6d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/D6d-D6#',
                'symbol': 'D_6d(D_6)',
                'unitary': {'N': 6, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/D6d-S12#',
                'symbol': 'D_6d(S_12)',
                'unitary': {'N': 6, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/D6d-C6v#',
                'symbol': 'D_6d(C_6v)',
                'unitary': {'N': 6, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'rotation/D7d#',
                'symbol': 'D_7d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 56,
                'record': 'magnetic/D7d-1p#',
                'symbol': "D_7d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'magnetic/D7d-D7#',
                'symbol': 'D_7d(D_7)',
                'unitary': {'N': 7, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'magnetic/D7d-S14#',
                'symbol': 'D_7d(S_14)',
                'unitary': {'N': 7, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'magnetic/D7d-C7v#',
                'symbol': 'D_7d(C_7v)',
                'unitary': {'N': 7, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'rotation/D8d#',
                'symbol': 'D_8d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 64,
                'record': 'magnetic/D8d-1p#',
                'symbol': "D_8d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'magnetic/D8d-D8#',
                'symbol': 'D_8d(D_8)',
                'unitary': {'N': 8, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'magnetic/D8d-S16#',
                'symbol': 'D_8d(S_16)',
                'unitary': {'N': 8, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'magnetic/D8d-C8v#',
                'symbol': 'D_8d(C_8v)',
                'unitary': {'N': 8, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'rotation/D9d#',
                'symbol': 'D_9d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 72,
                'record': 'magnetic/D9d-1p#',
                'symbol': "D_9d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'magnetic/D9d-D9#',
                'symbol': 'D_9d(D_9)',
                'unitary': {'N': 9, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'magnetic/D9d-S18#',
                'symbol': 'D_9d(S_18)',
                'unitary': {'N': 9, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'magnetic/D9d-C9v#',
                'symbol': 'D_9d(C_9v)',
                'unitary': {'N': 9, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'rotation/D10d#',
                'symbol': 'D_10d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 80,
                'record': 'magnetic/D10d-1p#',
                'symbol': "D_10d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'magnetic/D10d-D10#',
                'symbol': 'D_10d(D_10)',
                'unitary': {'N': 10, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'magnetic/D10d-S20#',
                'symbol': 'D_10d(S_20)',
                'unitary': {'N': 10, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'magnetic/D10d-C10v#',
                'symbol': 'D_10d(C_10v)',
                'unitary': {'N': 10, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'rotation/D11d#',
                'symbol': 'D_11d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 88,
                'record': 'magnetic/D11d-1p#',
                'symbol': "D_11d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'magnetic/D11d-D11#',
                'symbol': 'D_11d(D_11)',
                'unitary': {'N': 11, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'magnetic/D11d-S22#',
                'symbol': 'D_11d(S_22)',
                'unitary': {'N': 11, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'magnetic/D11d-C11v#',
                'symbol': 'D_11d(C_11v)',
                'unitary': {'N': 11, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'rotation/D12d#',
                'symbol': 'D_12d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 96,
                'record': 'magnetic/D12d-1p#',
                'symbol': "D_12d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'magnetic/D12d-D12#',
                'symbol': 'D_12d(D_12)',
                'unitary': {'N': 12, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'magnetic/D12d-S24#',
                'symbol': 'D_12d(S_24)',
                'unitary': {'N': 12, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'magnetic/D12d-C12v#',
                'symbol': 'D_12d(C_12v)',
                'unitary': {'N': 12, 'family': 'Cnv'}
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
            'index': 'n',
            'symmetrized_cube': [
                {'corepresentation': 'Eg', 'index': 'n', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': '3n', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': '2n', 'multiplicity': 1}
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
            'index': 'n',
            'symmetrized_cube': [
                {'corepresentation': 'Eu', 'index': 'n', 'multiplicity': 1},
                {'corepresentation': 'Eu', 'index': '3n', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'index': '2n', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/Dinfh#/character_functions/irrep_families',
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
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1g',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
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
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A2g',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 11, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 8, '2,1': 3, '2,2': 11, '3,1': 8},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 11, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 11, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1',
            'level': 'Eg',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1, 0, 1, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 7, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 3, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 7, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 7, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '2',
            'level': 'Eg',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 1, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 1]}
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
            'index': '3',
            'level': 'Eg',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 1, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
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
            'index': '4',
            'level': 'Eg',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1u',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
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
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A2u',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 11, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 8, '2,1': 3, '2,2': 11, '3,1': 8},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 11, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 11, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1',
            'level': 'Eu',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1, 0, 1, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 7, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 3, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 7, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 7, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '2',
            'level': 'Eu',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 1, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 1]}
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
            'index': '3',
            'level': 'Eu',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 1, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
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
            'index': '4',
            'level': 'Eu',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 7, '1,3': 0, '2,1': 0, '2,2': 23, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 7, '1,3': 17, '2,1': 7, '2,2': 23, '3,1': 17},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 7, '2,2': 23, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 23, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [2, 1, 2, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [2, 2, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [2, 0, 2]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [2, 0, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 17, '1,3': 0, '2,1': 0, '2,2': 43, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 17, '1,3': 33, '2,1': 17, '2,2': 43, '3,1': 33},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 17, '2,2': 43, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 0, '1,3': 20, '2,1': 0, '2,2': 43, '3,1': 20},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [3, 2, 4, 3, 2, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [3, 4, 4, 2, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [3, 0, 4, 0, 2]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [3, 0, 4, 0, 2]}
            }
        }
    ]
}
