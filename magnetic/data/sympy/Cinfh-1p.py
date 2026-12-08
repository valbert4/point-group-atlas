# Cinfh-1p (C_infh1'): data/json/Cinfh-1p.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'class_space': 'rotation/Cinfh#/character_functions/class_space',
    'clebsch_gordan': {
        'corepresentations': ['Ag', '1Eg', 'Au', '1Eu'],
        'group': "C_infh1'",
        'kind': 'family-law',
        'products': [
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': 'Ag'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ag'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': '1Eg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'n'},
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
                'b': {'corepresentation': 'Au'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Au'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eu', 'index': 'n'},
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
                'b': {'corepresentation': '1Eg', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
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
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Eg', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': {'corepresentation': 'Ag'},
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
                        'c': {'corepresentation': 'Ag'},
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
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Eg', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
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
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': 'Au'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eu', 'index': 'm'},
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
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eu', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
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
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': {'corepresentation': 'Au'},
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
                        'c': {'corepresentation': 'Au'},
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
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eu', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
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
                'a': {'corepresentation': 'Au'},
                'b': {'corepresentation': 'Au'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ag'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Au'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'n'},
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
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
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
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': {'corepresentation': 'Ag'},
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
                        'c': {'corepresentation': 'Ag'},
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
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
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
            'e1, e2 and f1, f2: the bases of the two factors in the stored form (the rotation-diagonal basis of section 9, or the two irreps of a pair, section 37.2); |1>, |2>: the partners of the result, C = E/sqrt(N) (section 38)',
            'every block satisfies (D1(h) (x) D2(h)) C = C D(h) for h in H and (U1 (x) U2) C = C* U for the representative, U = N in case (a) and ((0, 1), (1, 0)) on the two irreps of a pair in case (c); its rows and coefficients are the same at every index pair of its condition',
            'the rule of section 38: in a square the exchange-symmetric copies first, then the antisymmetric ones; otherwise row order; at multiplicity 1 the first nonzero entry of column 1 has a positive real part or is i times a positive number (case a), or is positive (case c)',
            'A_g (x) A_g: A_g |1> = e1 f1',
            'A_g (x) 1E_ng 2E_ng: 1E_ng 2E_ng |1> = e1 f1, |2> = e1 f2',
            'A_g (x) A_u: A_u |1> = e1 f1',
            'A_g (x) 1E_nu 2E_nu: 1E_nu 2E_nu |1> = e1 f1, |2> = e1 f2',
            '1E_mg 2E_mg (x) 1E_ng 2E_ng, m > n: 1E_(m-n)g 2E_(m-n)g |1> = e1 f2, |2> = e2 f1; 1E_(m+n)g 2E_(m+n)g |1> = e1 f1, |2> = e2 f2',
            '1E_mg 2E_mg (x) 1E_ng 2E_ng, m == n: A_g (kappa 1, exchange-symmetric) |1> = (e1 f2 + e2 f1)/sqrt2; A_g (kappa 2, exchange-antisymmetric) |1> = (i e1 f2 - i e2 f1)/sqrt2; 1E_2ng 2E_2ng |1> = e1 f1, |2> = e2 f2',
            '1E_mg 2E_mg (x) 1E_ng 2E_ng, m < n: 1E_(n-m)g 2E_(n-m)g |1> = e2 f1, |2> = e1 f2; 1E_(m+n)g 2E_(m+n)g |1> = e1 f1, |2> = e2 f2',
            '1E_mg 2E_mg (x) A_u: 1E_mu 2E_mu |1> = e1 f1, |2> = e2 f1',
            '1E_mg 2E_mg (x) 1E_nu 2E_nu, m > n: 1E_(m-n)u 2E_(m-n)u |1> = e1 f2, |2> = e2 f1; 1E_(m+n)u 2E_(m+n)u |1> = e1 f1, |2> = e2 f2',
            '1E_mg 2E_mg (x) 1E_nu 2E_nu, m == n: A_u (kappa 1, row order) |1> = (e1 f2 + e2 f1)/sqrt2; A_u (kappa 2, row order) |1> = (i e1 f2 - i e2 f1)/sqrt2; 1E_2nu 2E_2nu |1> = e1 f1, |2> = e2 f2',
            '1E_mg 2E_mg (x) 1E_nu 2E_nu, m < n: 1E_(n-m)u 2E_(n-m)u |1> = e2 f1, |2> = e1 f2; 1E_(m+n)u 2E_(m+n)u |1> = e1 f1, |2> = e2 f2',
            'A_u (x) A_u: A_g |1> = e1 f1',
            'A_u (x) 1E_nu 2E_nu: 1E_ng 2E_ng |1> = e1 f1, |2> = e1 f2',
            '1E_mu 2E_mu (x) 1E_nu 2E_nu, m > n: 1E_(m-n)g 2E_(m-n)g |1> = e1 f2, |2> = e2 f1; 1E_(m+n)g 2E_(m+n)g |1> = e1 f1, |2> = e2 f2',
            '1E_mu 2E_mu (x) 1E_nu 2E_nu, m == n: A_g (kappa 1, exchange-symmetric) |1> = (e1 f2 + e2 f1)/sqrt2; A_g (kappa 2, exchange-antisymmetric) |1> = (i e1 f2 - i e2 f1)/sqrt2; 1E_2ng 2E_2ng |1> = e1 f1, |2> = e2 f2',
            '1E_mu 2E_mu (x) 1E_nu 2E_nu, m < n: 1E_(n-m)g 2E_(n-m)g |1> = e2 f1, |2> = e1 f2; 1E_(m+n)g 2E_(m+n)g |1> = e1 f1, |2> = e2 f2'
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
                }
            }
        ],
        'classes': [
            {'component': 'Cphi', 't0': [0, 1], 't1': [1, 2]},
            {'component': 'iCphi', 't0': [0, 1], 't1': [1, 2]}
        ],
        'rows': [['Ag'], ['1Eg', '2Eg'], ['Au'], ['1Eu', '2Eu']]
    },
    'corepresentations': [
        {'N': {'diag': ['1'], 'form': 'diagonal'}, 'case': 'a', 'family': 'Ag'},
        {'case': 'c', 'family': '1Eg', 'index': 'n', 'partner': '2Eg'},
        {'N': {'diag': ['1'], 'form': 'diagonal'}, 'case': 'a', 'family': 'Au'},
        {'case': 'c', 'family': '1Eu', 'index': 'n', 'partner': '2Eu'}
    ],
    'domain': 'continuous',
    'fusion': {
        'condition_grammar': ['always', 'm == n', 'm != n', 'm > n', 'm < n'],
        'corepresentations': ['Ag', '1Eg', 'Au', '1Eu'],
        'index_grammar': ['m', 'n', 'm+n', 'm-n', 'n-m', '|m-n|', '2n'],
        'index_symbols': {'a': 'm', 'b': 'n', 'square': 'n'},
        'kind': 'family-law',
        'rules': [
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': 'Ag'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': '1Eg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Eg', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': 'Au'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Eu', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Eg', 'index': 'n'},
                'condition': 'm != n',
                'terms': [
                    {'corepresentation': '1Eg', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': '1Eg', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Eg', 'index': 'n'},
                'condition': 'm == n',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 2},
                    {'corepresentation': '1Eg', 'index': '2n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': 'Au'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Eu', 'index': 'm', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'm != n',
                'terms': [
                    {'corepresentation': '1Eu', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': '1Eu', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'm == n',
                'terms': [
                    {'corepresentation': 'Au', 'multiplicity': 2},
                    {'corepresentation': '1Eu', 'index': '2n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': 'Au'},
                'b': {'corepresentation': 'Au'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'Au'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Eg', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'm != n',
                'terms': [
                    {'corepresentation': '1Eg', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': '1Eg', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'm == n',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 2},
                    {'corepresentation': '1Eg', 'index': '2n', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/Cinfh#',
        'abstract_type': 'SO(2) x Z_2 x Z_2',
        'alternative_names': [{'source': 'ChenGuLiuWen2013', 'symbol': 'C_infh x Z_2^T'}],
        'centralizer': {'normalizer_index': 2, 'symbol': "C_infh1'"},
        'gap_smallgroup_id': 'rotation/Cinfh#/group/gap_smallgroup_id',
        'hermann_mauguin': "inf/m1'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/Cinf#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/Cinfh#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/Cinfh#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/Cinfh#'
            }
        },
        'magnetic_type': 'II',
        'normalizer': {'index': 2, 'symbol': "D_infh1'"},
        'preimage': 'magnetic-double/2Cinfh-1p#',
        'symbol': "C_infh1'",
        'symmetry_number': 'rotation/Cinfh#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/Cinfh#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'corepresentation': 'Ag',
                'dim': 1,
                'generator_degrees': [1],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            },
            {
                'case': 'c',
                'corepresentation': '1Eg',
                'dim': 2,
                'generator_degrees': [2],
                'hilbert_series': {'denominator': [2], 'numerator': [1]},
                'index': 'n'
            },
            {
                'case': 'a',
                'corepresentation': 'Au',
                'dim': 1,
                'generator_degrees': [2],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'c',
                'corepresentation': '1Eu',
                'dim': 2,
                'generator_degrees': [2],
                'hilbert_series': {'denominator': [2], 'numerator': [1]},
                'index': 'n'
            }
        ],
        'every_rank': {'electric': '1 for J even', 'electric-toroidal': '1 for J odd'},
        'multipoles': [
            {'J': 0, 'kind': 'electric', 'multiplicity': 1},
            {'J': 1, 'kind': 'electric', 'multiplicity': 0},
            {'J': 2, 'kind': 'electric', 'multiplicity': 1},
            {'J': 3, 'kind': 'electric', 'multiplicity': 0},
            {'J': 4, 'kind': 'electric', 'multiplicity': 1},
            {'J': 0, 'kind': 'electric-toroidal', 'multiplicity': 0},
            {'J': 1, 'kind': 'electric-toroidal', 'multiplicity': 1},
            {'J': 2, 'kind': 'electric-toroidal', 'multiplicity': 0},
            {'J': 3, 'kind': 'electric-toroidal', 'multiplicity': 1},
            {'J': 4, 'kind': 'electric-toroidal', 'multiplicity': 0}
        ],
        'rings': {
            'axial_even': 'rotation/Cinf#/invariants',
            'axial_odd': 'rotation/Cinfh#/invariants',
            'polar_even': 'rotation/Cinfh#/invariants',
            'polar_odd': 'rotation/Cinfh#/invariants'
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
                {'a': 2, 'b': 3, 'count': 0},
                {'a': 2, 'b': 4, 'count': 14},
                {'a': 3, 'b': 1, 'count': 0},
                {'a': 3, 'b': 2, 'count': 0},
                {'a': 3, 'b': 3, 'count': 0},
                {'a': 4, 'b': 1, 'count': 0},
                {'a': 4, 'b': 2, 'count': 14},
                {'a': 5, 'b': 1, 'count': 0}
            ],
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': [
                {'a': 1, 'b': 1, 'basis': []},
                {'a': 1, 'b': 2, 'basis': []},
                {'a': 1, 'b': 3, 'basis': []},
                {'a': 2, 'b': 1, 'basis': []},
                'rotation/Cinfh#/invariants/vector_pairs/1/polynomials/4',
                {'a': 3, 'b': 1, 'basis': []}
            ]
        },
        'vector_pairs': [
            {
                'counts': 'rotation/Cinfh#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/Cinfh#/invariants/vector_pairs/0/polynomials'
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
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 14},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 14},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {'a': 1, 'b': 2, 'basis': []},
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/Cinfh#/invariants/vector_pairs/0/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/Cinfh#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/Cinfh#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/Cinfh#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/Cinfh#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/Cinfh#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/Cinfh#/invariants/vector_pairs/1/polynomials'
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
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 14},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 14},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {'a': 1, 'b': 2, 'basis': []},
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/Cinfh#/invariants/vector_pairs/1/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/Cinfh#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/Cinfh#/invariants/vector_pairs/2/polynomials'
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
                    'rotation/Cinfh#/invariants/vector_pairs/2/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/Cinfh#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/Cinfh#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'condition_grammar': ['always', 'J even', 'J odd', 'J < 2n', 'J >= 2n'],
        'families': [
            {
                'case': 'a',
                'family': 'Ag',
                'kramers': False,
                'rules': {
                    'electric': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'electric-toroidal': [{'condition': 'J even', 'count': 0}, {'condition': 'J odd', 'count': 1}],
                    'magnetic': [{'condition': 'always', 'count': 0}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            },
            {
                'case': 'c',
                'family': '1Eg',
                'from': '1',
                'index': 'n',
                'kramers': True,
                'rules': {
                    'electric': [
                        {'condition': 'J even, J < 2n', 'count': 1},
                        {'condition': 'J even, J >= 2n', 'count': 3},
                        {'condition': 'J odd', 'count': 0}
                    ],
                    'electric-toroidal': [
                        {'condition': 'J even', 'count': 0},
                        {'condition': 'J odd, J < 2n', 'count': 1},
                        {'condition': 'J odd, J >= 2n', 'count': 3}
                    ],
                    'magnetic': [{'condition': 'J even', 'count': 0}, {'condition': 'J odd', 'count': 1}],
                    'magnetic-toroidal': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}]
                }
            },
            {
                'case': 'a',
                'family': 'Au',
                'kramers': False,
                'rules': {
                    'electric': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'electric-toroidal': [{'condition': 'J even', 'count': 0}, {'condition': 'J odd', 'count': 1}],
                    'magnetic': [{'condition': 'always', 'count': 0}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            },
            {
                'case': 'c',
                'family': '1Eu',
                'from': '1',
                'index': 'n',
                'kramers': True,
                'rules': {
                    'electric': [
                        {'condition': 'J even, J < 2n', 'count': 1},
                        {'condition': 'J even, J >= 2n', 'count': 3},
                        {'condition': 'J odd', 'count': 0}
                    ],
                    'electric-toroidal': [
                        {'condition': 'J even', 'count': 0},
                        {'condition': 'J odd, J < 2n', 'count': 1},
                        {'condition': 'J odd, J >= 2n', 'count': 3}
                    ],
                    'magnetic': [{'condition': 'J even', 'count': 0}, {'condition': 'J odd', 'count': 1}],
                    'magnetic-toroidal': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}]
                }
            }
        ],
        'file': 'data/level_couplings/Cinfh-1p.json.gz',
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
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic': {'denominator': [], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'blocks': ['1Eg', '2Eg'],
                'case': 'c',
                'dimension': 2,
                'index': '1',
                'kramers': True,
                'level': '1Eg',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '2', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'Ag', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 2, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [2], 'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 3, 0, 3]},
                    'electric-toroidal': {'count': [0, 1, 0, 3, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1, 0, 2]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1, 0, 2]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1]}
                }
            },
            {
                'blocks': ['1Eg', '2Eg'],
                'case': 'c',
                'dimension': 2,
                'index': '2',
                'kramers': True,
                'level': '1Eg',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '4', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'Ag', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 4, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 3]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1, 0, 0, 0, 2]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 2]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1]}
                }
            },
            {
                'blocks': ['1Eg', '2Eg'],
                'case': 'c',
                'dimension': 2,
                'index': '3',
                'kramers': True,
                'level': '1Eg',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '6', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'Ag', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 6, 'odd': 0},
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
                    'electric': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 0, 2]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 0, 0, 2]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1]}
                }
            },
            {
                'blocks': ['1Eg', '2Eg'],
                'case': 'c',
                'dimension': 2,
                'index': '4',
                'kramers': True,
                'level': '1Eg',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '8', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'Ag', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 8, 'odd': 0},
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
                    'electric': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 2]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 2]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1]}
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
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic': {'denominator': [], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'blocks': ['1Eu', '2Eu'],
                'case': 'c',
                'dimension': 2,
                'index': '1',
                'kramers': True,
                'level': '1Eu',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '2', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'Ag', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 2, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [2], 'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 3, 0, 3]},
                    'electric-toroidal': {'count': [0, 1, 0, 3, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1, 0, 2]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1, 0, 2]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1]}
                }
            },
            {
                'blocks': ['1Eu', '2Eu'],
                'case': 'c',
                'dimension': 2,
                'index': '2',
                'kramers': True,
                'level': '1Eu',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '4', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'Ag', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 4, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 3]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1, 0, 0, 0, 2]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 2]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1]}
                }
            },
            {
                'blocks': ['1Eu', '2Eu'],
                'case': 'c',
                'dimension': 2,
                'index': '3',
                'kramers': True,
                'level': '1Eu',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '6', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'Ag', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 6, 'odd': 0},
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
                    'electric': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 0, 2]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 0, 0, 2]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1]}
                }
            },
            {
                'blocks': ['1Eu', '2Eu'],
                'case': 'c',
                'dimension': 2,
                'index': '4',
                'kramers': True,
                'level': '1Eu',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '8', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'Ag', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 8, 'odd': 0},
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
                    'electric': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 2]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 2]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1]}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ag', 'multiplicity': 2},
                        {'corepresentation': '1Eg', 'index': '1', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '2', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '1', 'multiplicity': 1}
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
                    'electric': {'count': [2, 0, 6, 0, 6]},
                    'electric-toroidal': {'count': [0, 4, 0, 6, 0]},
                    'magnetic': {'count': [0, 3, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 0, 3]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [2, 0, 4]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 4, 0, 2]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 3]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1, 0, 2]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ag', 'multiplicity': 3},
                        {'corepresentation': '1Eg', 'index': '1', 'multiplicity': 2},
                        {'corepresentation': '1Eg', 'index': '2', 'multiplicity': 2},
                        {'corepresentation': '1Eg', 'index': '3', 'multiplicity': 1},
                        {'corepresentation': '1Eg', 'index': '4', 'multiplicity': 1}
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
                    'electric': {'count': [3, 0, 11, 0, 15]},
                    'electric-toroidal': {'count': [0, 7, 0, 13, 0]},
                    'magnetic': {'count': [0, 6, 0, 10, 0]},
                    'magnetic-toroidal': {'count': [2, 0, 8, 0, 10]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [3, 0, 8, 0, 4]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 7, 0, 6, 0, 2]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 6, 0, 4]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [2, 0, 6, 0, 2]}
                }
            }
        ],
        'symbols': {'index': 'n', 'rank': 'J'}
    },
    'schema': 'point-group-atlas/magnetic/group-continuous/1',
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            [{'corepresentation': 'Ag', 'multiplicity': 1}],
            [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 1, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 2, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 3, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 4, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 4, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 5, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 4, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 5, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 6, 'multiplicity': 1}
            ]
        ],
        'rule': "D^(J,p) | C_infh1' = A_x + sum_{n=1..J} 1E_nx 2E_nx,  x = g if p=+1 else u",
        'u': [
            [{'corepresentation': 'Au', 'multiplicity': 1}],
            [
                {'corepresentation': 'Au', 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 1, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Au', 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 2, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Au', 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 3, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Au', 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 4, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Au', 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 4, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 5, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Au', 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 4, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 5, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 6, 'multiplicity': 1}
            ]
        ]
    },
    'subduction_o3': 'rotation/Cinfh#/subduction_o3',
    'subgroup_classes': {
        'classes': 'rotation/Cinfh#/subduction_subgroups',
        'continuous': [
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'rotation/Cinf#',
                'symbol': 'C_inf'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "C_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Cinf-1p#',
                'symbol': "C_inf1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'rotation/Cinfh#',
                'symbol': 'C_infh'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "C_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Cinfh-Cinf#',
                'symbol': 'C_infh(C_inf)'
            }
        ],
        'edges': [
            {'lower': 'Cinf', 'upper': 'Cinf-1p'},
            {'lower': 'Cinf', 'upper': 'Cinfh'},
            {'lower': 'Cinf', 'upper': 'Cinfh-Cinf'},
            {'lower': 'Cinf-1p', 'upper': 'Cinfh-1p'},
            {'lower': 'Cinfh', 'upper': 'Cinfh-1p'},
            {'lower': 'Cinfh-Cinf', 'upper': 'Cinfh-1p'}
        ],
        'finite': [
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infh1'",
                'order': 1,
                'record': 'rotation/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "C_infh1'",
                'order': 2,
                'record': 'magnetic/C1-1p#',
                'symbol': "C_11'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infh1'",
                'order': 2,
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "C_infh1'",
                'order': 4,
                'record': 'magnetic/C2-1p#',
                'symbol': "C_21'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'Cn'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
                'order': 12,
                'record': 'magnetic/C12-C6#',
                'symbol': 'C_12(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infh1'",
                'order': 2,
                'record': 'rotation/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "C_infh1'",
                'order': 4,
                'record': 'magnetic/S2-1p#',
                'symbol': "S_21'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
                'order': 24,
                'record': 'magnetic/S24-C12#',
                'symbol': 'S_24(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infh1'",
                'order': 2,
                'record': 'rotation/C1h#',
                'symbol': 'C_1h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "C_infh1'",
                'order': 4,
                'record': 'magnetic/C1h-1p#',
                'symbol': "C_1h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "C_infh1'",
                'order': 2,
                'record': 'magnetic/C1h-C1#',
                'symbol': 'C_1h(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infh1'",
                'order': 4,
                'record': 'rotation/C2h#',
                'symbol': 'C_2h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "C_infh1'",
                'order': 8,
                'record': 'magnetic/C2h-1p#',
                'symbol': "C_2h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "C_infh1'",
                'order': 4,
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "C_infh1'",
                'order': 4,
                'record': 'magnetic/C2h-C1v#',
                'symbol': 'C_2h(C_1h)',
                'unitary': {'N': 1, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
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
                'normalizer': "C_infh1'",
                'order': 24,
                'record': 'magnetic/C12h-S12#',
                'symbol': 'C_12h(S_12)',
                'unitary': {'N': 6, 'family': 'S2n'}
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
            'index': 'n',
            'symmetrized_cube': [
                {'corepresentation': '1Eg', 'index': 'n', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': '3n', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': '2n', 'multiplicity': 1}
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
            'index': 'n',
            'symmetrized_cube': [
                {'corepresentation': '1Eu', 'index': 'n', 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': '3n', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': '2n', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/Cinfh#/character_functions/irrep_families',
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
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'Ag',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 18, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 4, '1,3': 14, '2,1': 4, '2,2': 18, '3,1': 14},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 18, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 18, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1',
            'level': '1Eg',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1, 0, 2]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 2]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 10, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 10, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 10, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '2',
            'level': '1Eg',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 2]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 2]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 2]}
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
            'index': '3',
            'level': '1Eg',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 0, 0, 2]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 2]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 2]}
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
            'index': '4',
            'level': '1Eg',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 2]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 2]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 2]}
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
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'Au',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 18, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 4, '1,3': 14, '2,1': 4, '2,2': 18, '3,1': 14},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 18, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 18, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1',
            'level': '1Eu',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1, 0, 2]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 2]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 10, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 10, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 10, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '2',
            'level': '1Eu',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 2]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 2]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 2]}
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
            'index': '3',
            'level': '1Eu',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 0, 0, 2]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 2]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 2]}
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
            'index': '4',
            'level': '1Eu',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 2]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 2]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 12, '1,3': 0, '2,1': 0, '2,2': 38, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 12, '1,3': 30, '2,1': 12, '2,2': 38, '3,1': 30},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 12, '2,2': 38, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 0, '1,3': 16, '2,1': 0, '2,2': 38, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [2, 2, 2]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [2, 3, 4]},
                'polar_even': {'denominator': [2, 2], 'numerator': [2, 0, 4]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [2, 0, 4]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 30, '1,3': 0, '2,1': 0, '2,2': 74, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 21, '1,2': 30, '1,3': 60, '2,1': 30, '2,2': 74, '3,1': 60},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 30, '2,2': 74, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 16, '1,2': 0, '1,3': 44, '2,1': 0, '2,2': 74, '3,1': 44},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [3, 4, 4, 2, 2]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [3, 6, 8, 4, 4]},
                'polar_even': {'denominator': [2, 2], 'numerator': [3, 0, 8, 0, 4]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [3, 0, 8, 0, 4]}
            }
        }
    ]
}
