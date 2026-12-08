# Dinfh-Cinfh (D_infh(C_infh)): data/json/Dinfh-Cinfh.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'class_space': 'rotation/Cinfh#/character_functions/class_space',
    'clebsch_gordan': {
        'corepresentations': ['Ag', '1Eg', '2Eg', 'Au', '1Eu', '2Eu'],
        'group': 'D_infh(C_infh)',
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
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': '2Eg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eg', 'index': 'n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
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
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eu', 'index': 'n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Eg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Eg', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Eg', 'index': 'n'},
                'condition': 'm == n',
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
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Eg', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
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
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eu', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eu', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'm == n',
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
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eu', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '2Eg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': 'Au'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eu', 'index': 'm'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eu', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'm == n',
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
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eu', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eu', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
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
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Au'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eg', 'index': 'n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'm == n',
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
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Eu', 'index': 'm'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            }
        ],
        'rules': [
            'e1, e2 and f1, f2: the bases of the two factors in the stored form (the rotation-diagonal basis of section 9, or the two irreps of a pair, section 37.2); |1>, |2>: the partners of the result, C = E/sqrt(N) (section 38)',
            'every block satisfies (D1(h) (x) D2(h)) C = C D(h) for h in H and (U1 (x) U2) C = C* U for the representative, U = N in case (a); its rows and coefficients are the same at every index pair of its condition',
            'the rule of section 38: in a square the exchange-symmetric copies first, then the antisymmetric ones; otherwise row order; at multiplicity 1 the first nonzero entry of column 1 has a positive real part or is i times a positive number (case a), or is positive (case c)',
            'A_g (x) A_g: A_g |1> = e1 f1',
            'A_g (x) 1E_ng: 1E_ng |1> = e1 f1',
            'A_g (x) 2E_ng: 2E_ng |1> = e1 f1',
            'A_g (x) A_u: A_u |1> = e1 f1',
            'A_g (x) 1E_nu: 1E_nu |1> = e1 f1',
            'A_g (x) 2E_nu: 2E_nu |1> = e1 f1',
            '1E_mg (x) 1E_ng: 1E_(m+n)g |1> = e1 f1',
            '1E_mg (x) 2E_ng, m > n: 1E_(m-n)g |1> = e1 f1',
            '1E_mg (x) 2E_ng, m == n: A_g |1> = e1 f1',
            '1E_mg (x) 2E_ng, m < n: 2E_(n-m)g |1> = e1 f1',
            '1E_mg (x) A_u: 1E_mu |1> = e1 f1',
            '1E_mg (x) 1E_nu: 1E_(m+n)u |1> = e1 f1',
            '1E_mg (x) 2E_nu, m > n: 1E_(m-n)u |1> = e1 f1',
            '1E_mg (x) 2E_nu, m == n: A_u |1> = e1 f1',
            '1E_mg (x) 2E_nu, m < n: 2E_(n-m)u |1> = e1 f1',
            '2E_mg (x) 2E_ng: 2E_(m+n)g |1> = e1 f1',
            '2E_mg (x) A_u: 2E_mu |1> = e1 f1',
            '2E_mg (x) 1E_nu, m > n: 2E_(m-n)u |1> = e1 f1',
            '2E_mg (x) 1E_nu, m == n: A_u |1> = e1 f1',
            '2E_mg (x) 1E_nu, m < n: 1E_(n-m)u |1> = e1 f1',
            '2E_mg (x) 2E_nu: 2E_(m+n)u |1> = e1 f1',
            'A_u (x) A_u: A_g |1> = e1 f1',
            'A_u (x) 1E_nu: 1E_ng |1> = e1 f1',
            'A_u (x) 2E_nu: 2E_ng |1> = e1 f1',
            '1E_mu (x) 1E_nu: 1E_(m+n)g |1> = e1 f1',
            '1E_mu (x) 2E_nu, m > n: 1E_(m-n)g |1> = e1 f1',
            '1E_mu (x) 2E_nu, m == n: A_g |1> = e1 f1',
            '1E_mu (x) 2E_nu, m < n: 2E_(n-m)g |1> = e1 f1',
            '2E_mu (x) 2E_nu: 2E_(m+n)g |1> = e1 f1'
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
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 1, 'constant': 0, 'index_symbol': 'n'},
                            'sin': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                        }
                    ],
                    'var': 'phi'
                },
                'iCphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 1, 'constant': 0, 'index_symbol': 'n'},
                            'sin': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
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
                            'harmonic': {'coefficient': 1, 'constant': 0, 'index_symbol': 'n'},
                            'sin': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                        }
                    ],
                    'var': 'phi'
                },
                'iCphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 1, 'constant': 0, 'index_symbol': 'n'},
                            'sin': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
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
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 1, 'constant': 0, 'index_symbol': 'n'},
                            'sin': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                        }
                    ],
                    'var': 'phi'
                },
                'iCphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(-1,1),
                            'harmonic': {'coefficient': 1, 'constant': 0, 'index_symbol': 'n'},
                            'sin': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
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
                            'harmonic': {'coefficient': 1, 'constant': 0, 'index_symbol': 'n'},
                            'sin': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                        }
                    ],
                    'var': 'phi'
                },
                'iCphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(-1,1),
                            'harmonic': {'coefficient': 1, 'constant': 0, 'index_symbol': 'n'},
                            'sin': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                        }
                    ],
                    'var': 'phi'
                }
            }
        ],
        'classes': [
            {'component': 'Cphi', 't0': [0, 1], 't1': [1, 1]},
            {'component': 'iCphi', 't0': [0, 1], 't1': [1, 1]}
        ],
        'rows': [['Ag'], ['1Eg'], ['2Eg'], ['Au'], ['1Eu'], ['2Eu']]
    },
    'corepresentations': [
        {
            'N': {'diag': ['1'], 'form': 'diagonal'},
            'case': 'a',
            'family': 'Ag',
            'indicator': {
                'integral': [
                    {
                        'chi': {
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
                        'component': 'c2p',
                        'mass': [1, 2]
                    },
                    {
                        'chi': {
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
                        'component': 'sv',
                        'mass': [1, 2]
                    }
                ],
                'value': 1
            }
        },
        {
            'N': {'diag': ['1'], 'form': 'diagonal'},
            'case': 'a',
            'family': '1Eg',
            'index': 'n',
            'indicator': {
                'integral': [
                    {
                        'chi': {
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
                        'component': 'c2p',
                        'mass': [1, 2]
                    },
                    {
                        'chi': {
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
                        'component': 'sv',
                        'mass': [1, 2]
                    }
                ],
                'value': 1
            }
        },
        {
            'N': {'diag': ['1'], 'form': 'diagonal'},
            'case': 'a',
            'family': '2Eg',
            'index': 'n',
            'indicator': {
                'integral': [
                    {
                        'chi': {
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
                        'component': 'c2p',
                        'mass': [1, 2]
                    },
                    {
                        'chi': {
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
                        'component': 'sv',
                        'mass': [1, 2]
                    }
                ],
                'value': 1
            }
        },
        {
            'N': {'diag': ['1'], 'form': 'diagonal'},
            'case': 'a',
            'family': 'Au',
            'indicator': {
                'integral': [
                    {
                        'chi': {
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
                        'component': 'c2p',
                        'mass': [1, 2]
                    },
                    {
                        'chi': {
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
                        'component': 'sv',
                        'mass': [1, 2]
                    }
                ],
                'value': 1
            }
        },
        {
            'N': {'diag': ['1'], 'form': 'diagonal'},
            'case': 'a',
            'family': '1Eu',
            'index': 'n',
            'indicator': {
                'integral': [
                    {
                        'chi': {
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
                        'component': 'c2p',
                        'mass': [1, 2]
                    },
                    {
                        'chi': {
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
                        'component': 'sv',
                        'mass': [1, 2]
                    }
                ],
                'value': 1
            }
        },
        {
            'N': {'diag': ['1'], 'form': 'diagonal'},
            'case': 'a',
            'family': '2Eu',
            'index': 'n',
            'indicator': {
                'integral': [
                    {
                        'chi': {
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
                        'component': 'c2p',
                        'mass': [1, 2]
                    },
                    {
                        'chi': {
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
                        'component': 'sv',
                        'mass': [1, 2]
                    }
                ],
                'value': 1
            }
        }
    ],
    'domain': 'continuous',
    'frame': {
        'matrix': [
            [Rational(1,1), Rational(0,1), Rational(0,1)],
            [Rational(0,1), Rational(1,1), Rational(0,1)],
            [Rational(0,1), Rational(0,1), Rational(1,1)]
        ]
    },
    'fusion': {
        'condition_grammar': ['always', 'm == n', 'm != n', 'm > n', 'm < n'],
        'corepresentations': ['Ag', '1Eg', '2Eg', 'Au', '1Eu', '2Eu'],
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
                'b': {'corepresentation': '2Eg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Eg', 'index': 'n', 'multiplicity': 1}]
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
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Eu', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Eg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Eg', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Eg', 'index': 'n'},
                'condition': 'm > n',
                'terms': [{'corepresentation': '1Eg', 'index': 'm-n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Eg', 'index': 'n'},
                'condition': 'm == n',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Eg', 'index': 'n'},
                'condition': 'm < n',
                'terms': [{'corepresentation': '2Eg', 'index': 'n-m', 'multiplicity': 1}]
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
                'condition': 'always',
                'terms': [{'corepresentation': '1Eu', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'm > n',
                'terms': [{'corepresentation': '1Eu', 'index': 'm-n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'm == n',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'm < n',
                'terms': [{'corepresentation': '2Eu', 'index': 'n-m', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '2Eg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Eg', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': 'Au'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Eu', 'index': 'm', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'm > n',
                'terms': [{'corepresentation': '2Eu', 'index': 'm-n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'm == n',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'm < n',
                'terms': [{'corepresentation': '1Eu', 'index': 'n-m', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Eu', 'index': 'm+n', 'multiplicity': 1}]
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
                'a': {'corepresentation': 'Au'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Eg', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '1Eu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Eg', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'm > n',
                'terms': [{'corepresentation': '1Eg', 'index': 'm-n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'm == n',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'm < n',
                'terms': [{'corepresentation': '2Eg', 'index': 'n-m', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eu', 'index': 'm'},
                'b': {'corepresentation': '2Eu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Eg', 'index': 'm+n', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'rotation/Dinfh#',
        'H': 'rotation/Cinfh#',
        'abstract_type': 'rotation/Dinfh#/group/abstract_type',
        'allowed_properties': [
            {
                'irrep': 'A2g',
                'jahn': 'aeV',
                'properties': ['the magnetization'],
                'spaces': ['axial-1']
            },
            {
                'irrep': 'A2g',
                'jahn': 'a{V2}',
                'properties': [
                    'the spontaneous Hall effect',
                    'the spontaneous Righi\u2013Leduc effect',
                    'the spontaneous Faraday effect'
                ],
                'spaces': ['axial-1']
            },
            {
                'irrep': 'A2g',
                'jahn': 'aV2',
                'properties': [
                    'the electrotoroidic effect',
                    'the spontaneous Nernst effect',
                    'the spontaneous Ettingshausen effect'
                ],
                'spaces': ['polar-2', 'axial-1']
            },
            {
                'irrep': 'A2u',
                'jahn': 'aeV[V2]',
                'properties': [
                    'piezomagnetism',
                    'the real part of second-harmonic generation by a magnetic dipole',
                    'the magnetoelectric effect quadratic in the electric field'
                ],
                'spaces': ['piezoelectric']
            },
            {
                'irrep': 'A2g',
                'jahn': 'ae[V2]V',
                'properties': ['linear magnetoresistance', 'the magneto-optic Kerr effect'],
                'spaces': ['electrogyration']
            },
            {
                'irrep': 'A2u',
                'jahn': 'aeV3',
                'properties': [
                    'the linear magneto-Seebeck effect',
                    'the linear magneto-Peltier effect',
                    'the real part of the second-order susceptibility of a magnetic dipole'
                ],
                'spaces': ['polar-1', 'axial-2', 'piezoelectric']
            },
            {
                'irrep': 'A2g',
                'jahn': 'a{V2}[V2]',
                'properties': [
                    'the quadratic anomalous Hall effect',
                    'the quadratic magneto-optic Kerr effect',
                    'nonmutual optical activity'
                ],
                'spaces': ['electrogyration']
            },
            {
                'irrep': 'A2g',
                'jahn': 'aV4',
                'properties': ['the imaginary part of the third-order susceptibility'],
                'spaces': ['polar-2', 'axial-1', 'electrogyration', 'electrogyration', 'photoelastic']
            },
            {
                'irrep': 'A2g',
                'jahn': 'aV2[V2]',
                'properties': [
                    'the imaginary part of second-harmonic generation induced by an electric field'
                ],
                'spaces': ['electrogyration', 'photoelastic']
            },
            {
                'irrep': 'A2g',
                'jahn': 'aV[V3]',
                'properties': ['the imaginary part of third-harmonic generation'],
                'spaces': ['third-harmonic']
            }
        ],
        'antiunitary_character': 'A2g',
        'centralizer': {
            'normalizer_index': {'reason': 'continuous-group', 'value': None},
            'symbol': "C_2h1'"
        },
        'gap_smallgroup_id': 'rotation/Dinfh#/group/gap_smallgroup_id',
        'hermann_mauguin': "inf/mm'",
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
                'record': 'rotation/Cinfv#'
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
        'magnetic_type': 'III',
        'normalizer': {'index': 2, 'symbol': "D_infh1'"},
        'preimage': 'magnetic-double/2Dinfh-Cinfh#',
        'subgroup': 'rotation/Dinfh#/subduction_subgroups/continuous/1',
        'symbol': 'D_infh(C_infh)',
        'symmetry_number': 'rotation/Dinfh#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/Dinfh#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'corepresentation': 'Ag',
                'dim': 1,
                'generator_degrees': [1],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            },
            {
                'case': 'a',
                'corepresentation': '1Eg',
                'dim': 1,
                'generator_degrees': [],
                'hilbert_series': {'denominator': [], 'numerator': [1]},
                'index': 'n'
            },
            {
                'case': 'a',
                'corepresentation': '2Eg',
                'dim': 1,
                'generator_degrees': [],
                'hilbert_series': {'denominator': [], 'numerator': [1]},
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
                'case': 'a',
                'corepresentation': '1Eu',
                'dim': 1,
                'generator_degrees': [],
                'hilbert_series': {'denominator': [], 'numerator': [1]},
                'index': 'n'
            },
            {
                'case': 'a',
                'corepresentation': '2Eu',
                'dim': 1,
                'generator_degrees': [],
                'hilbert_series': {'denominator': [], 'numerator': [1]},
                'index': 'n'
            }
        ],
        'every_rank': {
            'electric': '1 for J even',
            'electric-toroidal': '0',
            'magnetic': '1 for J odd',
            'magnetic-toroidal': '0'
        },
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
            {'J': 4, 'kind': 'electric-toroidal', 'multiplicity': 0},
            {'J': 0, 'kind': 'magnetic-toroidal', 'multiplicity': 0},
            {'J': 1, 'kind': 'magnetic-toroidal', 'multiplicity': 0},
            {'J': 2, 'kind': 'magnetic-toroidal', 'multiplicity': 0},
            {'J': 3, 'kind': 'magnetic-toroidal', 'multiplicity': 0},
            {'J': 4, 'kind': 'magnetic-toroidal', 'multiplicity': 0},
            {'J': 0, 'kind': 'magnetic', 'multiplicity': 0},
            {'J': 1, 'kind': 'magnetic', 'multiplicity': 1},
            {'J': 2, 'kind': 'magnetic', 'multiplicity': 0},
            {'J': 3, 'kind': 'magnetic', 'multiplicity': 1},
            {'J': 4, 'kind': 'magnetic', 'multiplicity': 0}
        ],
        'rings': {
            'axial_even': 'rotation/Dinf#/invariants',
            'axial_odd': 'rotation/Cinfv#/invariants',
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
                {'a': 2, 'b': 1, 'count': 3},
                {'a': 2, 'b': 2, 'count': 6},
                {'a': 2, 'b': 3, 'count': 7},
                {'a': 2, 'b': 4, 'count': 10},
                {'a': 3, 'b': 1, 'count': 0},
                {'a': 3, 'b': 2, 'count': 0},
                {'a': 3, 'b': 3, 'count': 0},
                {'a': 4, 'b': 1, 'count': 5},
                {'a': 4, 'b': 2, 'count': 10},
                {'a': 5, 'b': 1, 'count': 0}
            ],
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': [
                {'a': 1, 'b': 1, 'basis': []},
                {'a': 1, 'b': 2, 'basis': []},
                {'a': 1, 'b': 3, 'basis': []},
                {
                    'a': 2,
                    'b': 1,
                    'basis': [
                        {'0,2,0;0,0,1': Rational(1,1), '2,0,0;0,0,1': Rational(1,1)},
                        {'0,1,1;0,1,0': Rational(1,1), '1,0,1;1,0,0': Rational(1,1)},
                        {'0,0,2;0,0,1': Rational(1,1)}
                    ]
                },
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
                    {'a': 1, 'b': 1, 'count': 1},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 2},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 3},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 2},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 6},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 3}
                ],
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [{'0,1,0;1,0,0': Rational(-1,1), '1,0,0;0,1,0': Rational(1,1)}]
                    },
                    {'a': 1, 'b': 2, 'basis': []},
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {
                                '0,1,0;1,2,0': Rational(-1,1),
                                '0,1,0;3,0,0': Rational(-1,1),
                                '1,0,0;0,3,0': Rational(1,1),
                                '1,0,0;2,1,0': Rational(1,1)
                            },
                            {'0,1,0;1,0,2': Rational(-1,1), '1,0,0;0,1,2': Rational(1,1)}
                        ]
                    },
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/Dinfh#/invariants/vector_pairs/0/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {
                                '0,3,0;1,0,0': Rational(-1,1),
                                '1,2,0;0,1,0': Rational(1,1),
                                '2,1,0;1,0,0': Rational(-1,1),
                                '3,0,0;0,1,0': Rational(1,1)
                            },
                            {'0,1,2;1,0,0': Rational(-1,1), '1,0,2;0,1,0': Rational(1,1)}
                        ]
                    }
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
                    {'a': 2, 'b': 1, 'count': 3},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 7},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 5},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {'a': 1, 'b': 2, 'basis': []},
                    {'a': 1, 'b': 3, 'basis': []},
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {'0,2,0;0,0,1': Rational(1,1), '2,0,0;0,0,1': Rational(1,1)},
                            {'0,1,1;0,1,0': Rational(1,1), '1,0,1;1,0,0': Rational(1,1)},
                            {'0,0,2;0,0,1': Rational(1,1)}
                        ]
                    },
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
                    {'a': 1, 'b': 1, 'count': 1},
                    {'a': 1, 'b': 2, 'count': 1},
                    {'a': 1, 'b': 3, 'count': 2},
                    {'a': 1, 'b': 4, 'count': 2},
                    {'a': 1, 'b': 5, 'count': 3},
                    {'a': 2, 'b': 1, 'count': 3},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 7},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 2},
                    {'a': 3, 'b': 2, 'count': 3},
                    {'a': 3, 'b': 3, 'count': 6},
                    {'a': 4, 'b': 1, 'count': 5},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 3}
                ],
                'kinds': ['axial_even', 'axial_odd'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [{'0,1,0;1,0,0': Rational(-1,1), '1,0,0;0,1,0': Rational(1,1)}]
                    },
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
                                '0,1,0;1,2,0': Rational(-1,1),
                                '0,1,0;3,0,0': Rational(-1,1),
                                '1,0,0;0,3,0': Rational(1,1),
                                '1,0,0;2,1,0': Rational(1,1)
                            },
                            {'0,1,0;1,0,2': Rational(-1,1), '1,0,0;0,1,2': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {'0,2,0;0,0,1': Rational(1,1), '2,0,0;0,0,1': Rational(1,1)},
                            {'0,1,1;0,1,0': Rational(1,1), '1,0,1;1,0,0': Rational(1,1)},
                            {'0,0,2;0,0,1': Rational(1,1)}
                        ]
                    },
                    'rotation/Dinfh#/invariants/vector_pairs/2/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {
                                '0,3,0;1,0,0': Rational(-1,1),
                                '1,2,0;0,1,0': Rational(1,1),
                                '2,1,0;1,0,0': Rational(-1,1),
                                '3,0,0;0,1,0': Rational(1,1)
                            },
                            {'0,1,2;1,0,0': Rational(-1,1), '1,0,2;0,1,0': Rational(1,1)}
                        ]
                    }
                ]
            },
            {
                'counts': 'rotation/Cinfv#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/Cinfv#/invariants/vector_pairs/0/polynomials'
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
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [{'condition': 'J even', 'count': 0}, {'condition': 'J odd', 'count': 1}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            },
            {
                'case': 'a',
                'family': '1Eg',
                'from': '1',
                'index': 'n',
                'kramers': False,
                'rules': {
                    'electric': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [{'condition': 'J even', 'count': 0}, {'condition': 'J odd', 'count': 1}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            },
            {
                'case': 'a',
                'family': '2Eg',
                'from': '1',
                'index': 'n',
                'kramers': False,
                'rules': {
                    'electric': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [{'condition': 'J even', 'count': 0}, {'condition': 'J odd', 'count': 1}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            },
            {
                'case': 'a',
                'family': 'Au',
                'kramers': False,
                'rules': {
                    'electric': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [{'condition': 'J even', 'count': 0}, {'condition': 'J odd', 'count': 1}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            },
            {
                'case': 'a',
                'family': '1Eu',
                'from': '1',
                'index': 'n',
                'kramers': False,
                'rules': {
                    'electric': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [{'condition': 'J even', 'count': 0}, {'condition': 'J odd', 'count': 1}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            },
            {
                'case': 'a',
                'family': '2Eu',
                'from': '1',
                'index': 'n',
                'kramers': False,
                'rules': {
                    'electric': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [{'condition': 'J even', 'count': 0}, {'condition': 'J odd', 'count': 1}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            }
        ],
        'file': 'data/level_couplings/Dinfh-Cinfh.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'Ag',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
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
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'index': '1',
                'kramers': False,
                'level': '1Eg',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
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
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'index': '2',
                'kramers': False,
                'level': '1Eg',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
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
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'index': '3',
                'kramers': False,
                'level': '1Eg',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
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
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'index': '4',
                'kramers': False,
                'level': '1Eg',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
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
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'index': '1',
                'kramers': False,
                'level': '2Eg',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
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
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'index': '2',
                'kramers': False,
                'level': '2Eg',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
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
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'index': '3',
                'kramers': False,
                'level': '2Eg',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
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
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'index': '4',
                'kramers': False,
                'level': '2Eg',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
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
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'Au',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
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
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'index': '1',
                'kramers': False,
                'level': '1Eu',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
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
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'index': '2',
                'kramers': False,
                'level': '1Eu',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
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
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'index': '3',
                'kramers': False,
                'level': '1Eu',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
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
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'index': '4',
                'kramers': False,
                'level': '1Eu',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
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
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'index': '1',
                'kramers': False,
                'level': '2Eu',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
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
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'index': '2',
                'kramers': False,
                'level': '2Eu',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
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
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'index': '3',
                'kramers': False,
                'level': '2Eu',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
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
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'index': '4',
                'kramers': False,
                'level': '2Eu',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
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
                    'magnetic': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 3},
                        {'index': '1', 'irrep': 'Eg', 'multiplicity': 2},
                        {'index': '2', 'irrep': 'Eg', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 7,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [3, 0, 6, 0, 6]},
                    'electric-toroidal': {'count': [0, 2, 0, 3, 0]},
                    'magnetic': {'count': [0, 5, 0, 6, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 3, 0, 3]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [3, 0, 3]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 2, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 5, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 0, 3]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 5},
                        {'index': '1', 'irrep': 'Eg', 'multiplicity': 4},
                        {'index': '2', 'irrep': 'Eg', 'multiplicity': 3},
                        {'index': '3', 'irrep': 'Eg', 'multiplicity': 2},
                        {'index': '4', 'irrep': 'Eg', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 13,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [5, 0, 12, 0, 15]},
                    'electric-toroidal': {'count': [0, 4, 0, 9, 0]},
                    'magnetic': {'count': [0, 9, 0, 14, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 7, 0, 10]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [5, 0, 7, 0, 3]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 4, 0, 5, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 9, 0, 5, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 0, 7, 0, 3]}
                }
            }
        ],
        'symbols': {'index': 'n', 'rank': 'J'}
    },
    'level_operators': [],
    'orbit_space': {
        'G': 'rotation/Dinfh#/orbit_space',
        'H': 'rotation/Cinfh#/orbit_space',
        'images': {
            'axial_even': 'rotation/Dinf#/orbit_space',
            'axial_odd': 'rotation/Cinfv#/orbit_space',
            'polar_even': 'rotation/Dinfh#/orbit_space',
            'polar_odd': 'rotation/Dinfh#/orbit_space'
        }
    },
    'representative': {'component': 'c2p', 'turn': [0, 1]},
    'schema': 'point-group-atlas/magnetic/group-continuous/1',
    'signs': [
        {'component': 'Cphi', 'sign': 1},
        {'component': 'c2p', 'sign': -1},
        {'component': 'iCphi', 'sign': 1},
        {'component': 'sv', 'sign': -1}
    ],
    'splitting': [
        {
            'blocks': [
                {
                    'cases': [
                        {
                            'N': Rational(1,1),
                            'condition': 'always',
                            'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                        }
                    ],
                    'copy': 1,
                    'corepresentation': 'Ag'
                }
            ],
            'irrep': 'A1g',
            'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'cases': [
                        {
                            'N': Rational(1,1),
                            'condition': 'always',
                            'partners': [
                                {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                            ]
                        }
                    ],
                    'copy': 1,
                    'corepresentation': 'Ag'
                }
            ],
            'irrep': 'A2g',
            'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'cases': [
                        {
                            'N': Rational(1,1),
                            'condition': 'n even',
                            'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}]
                        },
                        {
                            'N': Rational(1,1),
                            'condition': 'n odd',
                            'partners': [
                                {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]}
                            ]
                        }
                    ],
                    'copy': 1,
                    'corepresentation': '1Eg',
                    'index': 'n'
                },
                {
                    'cases': [
                        {
                            'N': Rational(1,1),
                            'condition': 'n even',
                            'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                        },
                        {
                            'N': Rational(1,1),
                            'condition': 'n odd',
                            'partners': [
                                {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                            ]
                        }
                    ],
                    'copy': 1,
                    'corepresentation': '2Eg',
                    'index': 'n'
                }
            ],
            'index': 'n',
            'irrep': 'Eg',
            'terms': [
                {'corepresentation': '1Eg', 'index': 'n', 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 'n', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'cases': [
                        {
                            'N': Rational(1,1),
                            'condition': 'always',
                            'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                        }
                    ],
                    'copy': 1,
                    'corepresentation': 'Au'
                }
            ],
            'irrep': 'A1u',
            'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'cases': [
                        {
                            'N': Rational(1,1),
                            'condition': 'always',
                            'partners': [
                                {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                            ]
                        }
                    ],
                    'copy': 1,
                    'corepresentation': 'Au'
                }
            ],
            'irrep': 'A2u',
            'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'cases': [
                        {
                            'N': Rational(1,1),
                            'condition': 'n even',
                            'partners': [
                                {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]}
                            ]
                        },
                        {
                            'N': Rational(1,1),
                            'condition': 'n odd',
                            'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}]
                        }
                    ],
                    'copy': 1,
                    'corepresentation': '1Eu',
                    'index': 'n'
                },
                {
                    'cases': [
                        {
                            'N': Rational(1,1),
                            'condition': 'n even',
                            'partners': [
                                {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                            ]
                        },
                        {
                            'N': Rational(1,1),
                            'condition': 'n odd',
                            'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                        }
                    ],
                    'copy': 1,
                    'corepresentation': '2Eu',
                    'index': 'n'
                }
            ],
            'index': 'n',
            'irrep': 'Eu',
            'terms': [
                {'corepresentation': '1Eu', 'index': 'n', 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 'n', 'multiplicity': 1}
            ]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'J_max': 4,
            'J_min': 0,
            'block_count': 25,
            'blocks': [
                {
                    'J': 0,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 1},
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
                    'corepresentation': '1Eu',
                    'dim': 1,
                    'from': {'index': '1', 'irrep': 'Eu', 'kappa': 1},
                    'index': '1',
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': '2Eu',
                    'dim': 1,
                    'from': {'index': '1', 'irrep': 'Eu', 'kappa': 1},
                    'index': '1',
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'corepresentation': '1Eg',
                    'dim': 1,
                    'from': {'index': '1', 'irrep': 'Eg', 'kappa': 1},
                    'index': '1',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': '1Eg',
                    'dim': 1,
                    'from': {'index': '2', 'irrep': 'Eg', 'kappa': 1},
                    'index': '2',
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'corepresentation': '2Eg',
                    'dim': 1,
                    'from': {'index': '1', 'irrep': 'Eg', 'kappa': 1},
                    'index': '1',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': '2Eg',
                    'dim': 1,
                    'from': {'index': '2', 'irrep': 'Eg', 'kappa': 1},
                    'index': '2',
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 1},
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
                    'corepresentation': '1Eu',
                    'dim': 1,
                    'from': {'index': '1', 'irrep': 'Eu', 'kappa': 1},
                    'index': '1',
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'corepresentation': '1Eu',
                    'dim': 1,
                    'from': {'index': '2', 'irrep': 'Eu', 'kappa': 1},
                    'index': '2',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': '1Eu',
                    'dim': 1,
                    'from': {'index': '3', 'irrep': 'Eu', 'kappa': 1},
                    'index': '3',
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'corepresentation': '2Eu',
                    'dim': 1,
                    'from': {'index': '1', 'irrep': 'Eu', 'kappa': 1},
                    'index': '1',
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'corepresentation': '2Eu',
                    'dim': 1,
                    'from': {'index': '2', 'irrep': 'Eu', 'kappa': 1},
                    'index': '2',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': '2Eu',
                    'dim': 1,
                    'from': {'index': '3', 'irrep': 'Eu', 'kappa': 1},
                    'index': '3',
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': '1Eg',
                    'dim': 1,
                    'from': {'index': '1', 'irrep': 'Eg', 'kappa': 1},
                    'index': '1',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '1Eg',
                    'dim': 1,
                    'from': {'index': '2', 'irrep': 'Eg', 'kappa': 1},
                    'index': '2',
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': '1Eg',
                    'dim': 1,
                    'from': {'index': '3', 'irrep': 'Eg', 'kappa': 1},
                    'index': '3',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '1Eg',
                    'dim': 1,
                    'from': {'index': '4', 'irrep': 'Eg', 'kappa': 1},
                    'index': '4',
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': '2Eg',
                    'dim': 1,
                    'from': {'index': '1', 'irrep': 'Eg', 'kappa': 1},
                    'index': '1',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '2Eg',
                    'dim': 1,
                    'from': {'index': '2', 'irrep': 'Eg', 'kappa': 1},
                    'index': '2',
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': '2Eg',
                    'dim': 1,
                    'from': {'index': '3', 'irrep': 'Eg', 'kappa': 1},
                    'index': '3',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '2Eg',
                    'dim': 1,
                    'from': {'index': '4', 'irrep': 'Eg', 'kappa': 1},
                    'index': '4',
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1}]
                }
            ],
            'vector_count': 25
        },
        'from': 'rotation/Dinfh#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            [{'corepresentation': 'Ag', 'multiplicity': 1}],
            [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 1, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 2, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 3, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 4, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 4, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 4, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 4, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 5, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 5, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 4, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 4, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 5, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 5, 'multiplicity': 1},
                {'corepresentation': '1Eg', 'index': 6, 'multiplicity': 1},
                {'corepresentation': '2Eg', 'index': 6, 'multiplicity': 1}
            ]
        ],
        'rule': 'D^(J,p) | D_infh(C_infh) = A_x + sum_{n=1..J} (1E_nx + 2E_nx),  x = g if p=+1 else u',
        'u': [
            [{'corepresentation': 'Au', 'multiplicity': 1}],
            [
                {'corepresentation': 'Au', 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 1, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Au', 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 2, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Au', 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 3, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Au', 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 4, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 4, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Au', 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 4, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 4, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 5, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 5, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Au', 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 4, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 4, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 5, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 5, 'multiplicity': 1},
                {'corepresentation': '1Eu', 'index': 6, 'multiplicity': 1},
                {'corepresentation': '2Eu', 'index': 6, 'multiplicity': 1}
            ]
        ]
    },
    'subduction_o3': 'rotation/Cinfh#/subduction_o3',
    'subgroup_classes': {
        'classes': 'rotation/Dinfh#/subduction_subgroups',
        'continuous': [
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/Cinf#',
                'symbol': 'C_inf'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/Cinfh#',
                'symbol': 'C_infh'
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infh)',
                'record': 'magnetic/Cinfv-Cinf#',
                'symbol': 'C_infv(C_inf)'
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infh)',
                'record': 'magnetic/Dinf-Cinf#',
                'symbol': 'D_inf(C_inf)'
            }
        ],
        'edges': [
            {'lower': 'Cinf', 'upper': 'Cinfh'},
            {'lower': 'Cinf', 'upper': 'Cinfv-Cinf'},
            {'lower': 'Cinf', 'upper': 'Dinf-Cinf'},
            {'lower': 'Cinfh', 'upper': 'Dinfh-Cinfh'},
            {'lower': 'Cinfv-Cinf', 'upper': 'Dinfh-Cinfh'},
            {'lower': 'Dinf-Cinf', 'upper': 'Dinfh-Cinfh'}
        ],
        'finite': [
            {
                'centralizer': 'D_infh(C_infh)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'D_infh(C_infh)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C4#',
                'symbol': 'C_4'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C5#',
                'symbol': 'C_5'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C6#',
                'symbol': 'C_6'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C7#',
                'symbol': 'C_7'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C8#',
                'symbol': 'C_8'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C9#',
                'symbol': 'C_9'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C10#',
                'symbol': 'C_10'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C11#',
                'symbol': 'C_11'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C12#',
                'symbol': 'C_12'
            },
            {
                'centralizer': 'D_infh(C_infh)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/S4#',
                'symbol': 'S_4'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/S6#',
                'symbol': 'S_6'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/S8#',
                'symbol': 'S_8'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/S10#',
                'symbol': 'S_10'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/S12#',
                'symbol': 'S_12'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/S14#',
                'symbol': 'S_14'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/S16#',
                'symbol': 'S_16'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/S18#',
                'symbol': 'S_18'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/S20#',
                'symbol': 'S_20'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/S22#',
                'symbol': 'S_22'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/S24#',
                'symbol': 'S_24'
            },
            {
                'centralizer': 'D_infh(C_infh)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C1h#',
                'symbol': 'C_1h'
            },
            {
                'centralizer': 'D_infh(C_infh)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C2h#',
                'symbol': 'C_2h'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C3h#',
                'symbol': 'C_3h'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C4h#',
                'symbol': 'C_4h'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C5h#',
                'symbol': 'C_5h'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C6h#',
                'symbol': 'C_6h'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C7h#',
                'symbol': 'C_7h'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C8h#',
                'symbol': 'C_8h'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C9h#',
                'symbol': 'C_9h'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C10h#',
                'symbol': 'C_10h'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C11h#',
                'symbol': 'C_11h'
            },
            {
                'centralizer': 'C_infh',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infh)',
                'record': 'rotation/C12h#',
                'symbol': 'C_12h'
            },
            {
                'centralizer': 'D_2h(C_2h)',
                'magnetic_type': 'III',
                'normalizer': 'D_2h(C_2h)',
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': 'D_2h(C_2h)',
                'magnetic_type': 'III',
                'normalizer': 'D_4h(C_4h)',
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_6h(C_6h)',
                'record': 'magnetic/C3v-C3#',
                'symbol': 'C_3v(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_8h(C_8h)',
                'record': 'magnetic/C4v-C4#',
                'symbol': 'C_4v(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_10h(C_10h)',
                'record': 'magnetic/C5v-C5#',
                'symbol': 'C_5v(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_12h(C_12h)',
                'record': 'magnetic/C6v-C6#',
                'symbol': 'C_6v(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_14h(C_14h)',
                'record': 'magnetic/C7v-C7#',
                'symbol': 'C_7v(C_7)',
                'unitary': {'N': 7, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_16h(C_16h)',
                'record': 'magnetic/C8v-C8#',
                'symbol': 'C_8v(C_8)',
                'unitary': {'N': 8, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_18h(C_18h)',
                'record': 'magnetic/C9v-C9#',
                'symbol': 'C_9v(C_9)',
                'unitary': {'N': 9, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_20h(C_20h)',
                'record': 'magnetic/C10v-C10#',
                'symbol': 'C_10v(C_10)',
                'unitary': {'N': 10, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_22h(C_22h)',
                'record': 'magnetic/C11v-C11#',
                'symbol': 'C_11v(C_11)',
                'unitary': {'N': 11, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_24h(C_24h)',
                'record': 'magnetic/C12v-C12#',
                'symbol': 'C_12v(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            },
            {
                'centralizer': 'D_2h(C_2h)',
                'magnetic_type': 'III',
                'normalizer': 'D_2h(C_2h)',
                'record': 'magnetic/D1-C1#',
                'symbol': 'D_1(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': 'D_2h(C_2h)',
                'magnetic_type': 'III',
                'normalizer': 'D_4h(C_4h)',
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_6h(C_6h)',
                'record': 'magnetic/D3-C3#',
                'symbol': 'D_3(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_8h(C_8h)',
                'record': 'magnetic/D4-C4#',
                'symbol': 'D_4(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_10h(C_10h)',
                'record': 'magnetic/D5-C5#',
                'symbol': 'D_5(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_12h(C_12h)',
                'record': 'magnetic/D6-C6#',
                'symbol': 'D_6(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_14h(C_14h)',
                'record': 'magnetic/D7-C7#',
                'symbol': 'D_7(C_7)',
                'unitary': {'N': 7, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_16h(C_16h)',
                'record': 'magnetic/D8-C8#',
                'symbol': 'D_8(C_8)',
                'unitary': {'N': 8, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_18h(C_18h)',
                'record': 'magnetic/D9-C9#',
                'symbol': 'D_9(C_9)',
                'unitary': {'N': 9, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_20h(C_20h)',
                'record': 'magnetic/D10-C10#',
                'symbol': 'D_10(C_10)',
                'unitary': {'N': 10, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_22h(C_22h)',
                'record': 'magnetic/D11-C11#',
                'symbol': 'D_11(C_11)',
                'unitary': {'N': 11, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_24h(C_24h)',
                'record': 'magnetic/D12-C12#',
                'symbol': 'D_12(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            },
            {
                'centralizer': 'D_2h(C_2h)',
                'magnetic_type': 'III',
                'normalizer': 'D_2h(C_2h)',
                'record': 'magnetic/D1h-C1v#',
                'symbol': 'D_1h(C_1h)',
                'unitary': {'N': 1, 'family': 'Cnh'}
            },
            {
                'centralizer': 'D_2h(C_2h)',
                'magnetic_type': 'III',
                'normalizer': 'D_4h(C_4h)',
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'N': 2, 'family': 'Cnh'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_6h(C_6h)',
                'record': 'magnetic/D3h-C3h#',
                'symbol': 'D_3h(C_3h)',
                'unitary': {'N': 3, 'family': 'Cnh'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_8h(C_8h)',
                'record': 'magnetic/D4h-C4h#',
                'symbol': 'D_4h(C_4h)',
                'unitary': {'N': 4, 'family': 'Cnh'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_10h(C_10h)',
                'record': 'magnetic/D5h-C5h#',
                'symbol': 'D_5h(C_5h)',
                'unitary': {'N': 5, 'family': 'Cnh'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_12h(C_12h)',
                'record': 'magnetic/D6h-C6h#',
                'symbol': 'D_6h(C_6h)',
                'unitary': {'N': 6, 'family': 'Cnh'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_14h(C_14h)',
                'record': 'magnetic/D7h-C7h#',
                'symbol': 'D_7h(C_7h)',
                'unitary': {'N': 7, 'family': 'Cnh'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_16h(C_16h)',
                'record': 'magnetic/D8h-C8h#',
                'symbol': 'D_8h(C_8h)',
                'unitary': {'N': 8, 'family': 'Cnh'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_18h(C_18h)',
                'record': 'magnetic/D9h-C9h#',
                'symbol': 'D_9h(C_9h)',
                'unitary': {'N': 9, 'family': 'Cnh'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_20h(C_20h)',
                'record': 'magnetic/D10h-C10h#',
                'symbol': 'D_10h(C_10h)',
                'unitary': {'N': 10, 'family': 'Cnh'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_22h(C_22h)',
                'record': 'magnetic/D11h-C11h#',
                'symbol': 'D_11h(C_11h)',
                'unitary': {'N': 11, 'family': 'Cnh'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_24h(C_24h)',
                'record': 'magnetic/D12h-C12h#',
                'symbol': 'D_12h(C_12h)',
                'unitary': {'N': 12, 'family': 'Cnh'}
            },
            {
                'centralizer': 'D_2h(C_2h)',
                'magnetic_type': 'III',
                'normalizer': 'D_2h(C_2h)',
                'record': 'magnetic/D1d-S2#',
                'symbol': 'D_1d(S_2)',
                'unitary': {'N': 1, 'family': 'S2n'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_4h(C_4h)',
                'record': 'magnetic/D2d-S4#',
                'symbol': 'D_2d(S_4)',
                'unitary': {'N': 2, 'family': 'S2n'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_6h(C_6h)',
                'record': 'magnetic/D3d-S6#',
                'symbol': 'D_3d(S_6)',
                'unitary': {'N': 3, 'family': 'S2n'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_8h(C_8h)',
                'record': 'magnetic/D4d-S8#',
                'symbol': 'D_4d(S_8)',
                'unitary': {'N': 4, 'family': 'S2n'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_10h(C_10h)',
                'record': 'magnetic/D5d-S10#',
                'symbol': 'D_5d(S_10)',
                'unitary': {'N': 5, 'family': 'S2n'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_12h(C_12h)',
                'record': 'magnetic/D6d-S12#',
                'symbol': 'D_6d(S_12)',
                'unitary': {'N': 6, 'family': 'S2n'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_14h(C_14h)',
                'record': 'magnetic/D7d-S14#',
                'symbol': 'D_7d(S_14)',
                'unitary': {'N': 7, 'family': 'S2n'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_16h(C_16h)',
                'record': 'magnetic/D8d-S16#',
                'symbol': 'D_8d(S_16)',
                'unitary': {'N': 8, 'family': 'S2n'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_18h(C_18h)',
                'record': 'magnetic/D9d-S18#',
                'symbol': 'D_9d(S_18)',
                'unitary': {'N': 9, 'family': 'S2n'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_20h(C_20h)',
                'record': 'magnetic/D10d-S20#',
                'symbol': 'D_10d(S_20)',
                'unitary': {'N': 10, 'family': 'S2n'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_22h(C_22h)',
                'record': 'magnetic/D11d-S22#',
                'symbol': 'D_11d(S_22)',
                'unitary': {'N': 11, 'family': 'S2n'}
            },
            {
                'centralizer': 'C_2h',
                'magnetic_type': 'III',
                'normalizer': 'D_24h(C_24h)',
                'record': 'magnetic/D12d-S24#',
                'symbol': 'D_12d(S_24)',
                'unitary': {'N': 12, 'family': 'S2n'}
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
            'antisymmetrized_square': [],
            'corepresentation': '1Eg',
            'index': 'n',
            'symmetrized_cube': [{'corepresentation': '1Eg', 'index': '3n', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1Eg', 'index': '2n', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2Eg',
            'index': 'n',
            'symmetrized_cube': [{'corepresentation': '2Eg', 'index': '3n', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2Eg', 'index': '2n', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'Au',
            'symmetrized_cube': [{'corepresentation': 'Au', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1Eu',
            'index': 'n',
            'symmetrized_cube': [{'corepresentation': '1Eu', 'index': '3n', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1Eg', 'index': '2n', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2Eu',
            'index': 'n',
            'symmetrized_cube': [{'corepresentation': '2Eu', 'index': '3n', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2Eg', 'index': '2n', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'rotation/Cinfh#/character_functions/irrep_families',
    'vector_series': [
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
            'level': 'Ag',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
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
            'index': '1',
            'level': '1Eg',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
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
            'index': '2',
            'level': '1Eg',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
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
            'index': '3',
            'level': '1Eg',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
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
            'index': '4',
            'level': '1Eg',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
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
            'index': '1',
            'level': '2Eg',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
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
            'index': '2',
            'level': '2Eg',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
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
            'index': '3',
            'level': '2Eg',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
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
            'index': '4',
            'level': '2Eg',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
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
            'level': 'Au',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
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
            'index': '1',
            'level': '1Eu',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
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
            'index': '2',
            'level': '1Eu',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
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
            'index': '3',
            'level': '1Eu',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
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
            'index': '4',
            'level': '1Eu',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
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
            'index': '1',
            'level': '2Eu',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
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
            'index': '2',
            'level': '2Eu',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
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
            'index': '3',
            'level': '2Eu',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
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
            'index': '4',
            'level': '2Eu',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 19, '1,3': 0, '2,1': 0, '2,2': 35, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 11, '1,2': 19, '1,3': 26, '2,1': 19, '2,2': 35, '3,1': 26},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 19, '2,2': 35, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 8, '1,2': 0, '1,3': 20, '2,1': 0, '2,2': 35, '3,1': 20},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [3, 2, 3, 1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [3, 2, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [3, 0, 3]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [3, 0, 3]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 39, '1,3': 0, '2,1': 0, '2,2': 74, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 21, '1,2': 39, '1,3': 57, '2,1': 39, '2,2': 74, '3,1': 57},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 39, '2,2': 74, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 16, '1,2': 0, '1,3': 47, '2,1': 0, '2,2': 74, '3,1': 47},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [5, 4, 7, 5, 3, 1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [5, 4, 3, 2, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [5, 0, 7, 0, 3]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [5, 0, 7, 0, 3]}
            }
        }
    ]
}
