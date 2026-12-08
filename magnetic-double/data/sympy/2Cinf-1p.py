# 2Cinf-1p (2C_inf1'): data/json/2Cinf-1p.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_components': [
        {
            'component': 'Cphi',
            'inverse': {'component': 'Cphi', 't_multiplier': -1, 't_offset': [1, 1]},
            'square': {'component': 'Cphi', 't_multiplier': 2, 't_offset': [1, 1]}
        }
    ],
    'class_space': 'double/2Cinf#/character_functions/class_space',
    'clebsch_gordan': {
        'corepresentations': ['A', '1E', '1Eh'],
        'group': "2C_inf1'",
        'kind': 'family-law',
        'products': [
            {
                'a': {'corepresentation': 'A'},
                'b': {'corepresentation': '1Eh', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eh', 'index': 'n'},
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
                'a': {'corepresentation': '1E', 'index': 'm'},
                'b': {'corepresentation': '1Eh', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eh', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eh', 'index': 'm+n'},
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
                'a': {'corepresentation': '1E', 'index': 'm'},
                'b': {'corepresentation': '1Eh', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eh', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eh', 'index': 'm+n'},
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
                'a': {'corepresentation': '1Eh', 'index': 'm'},
                'b': {'corepresentation': '1Eh', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1E', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1E', 'index': 'm+n'},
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
                'a': {'corepresentation': '1Eh', 'index': 'm'},
                'b': {'corepresentation': '1Eh', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': {'corepresentation': 'A'},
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
                        'c': {'corepresentation': 'A'},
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
                        'c': {'corepresentation': '1E', 'index': '2n'},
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
                'a': {'corepresentation': '1Eh', 'index': 'm'},
                'b': {'corepresentation': '1Eh', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1E', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1E', 'index': 'm+n'},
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
            'A (x) 1E_n 2E_n, a vector and a spinor factor: 1E_n 2E_n |1> = e1 f1, |2> = e1 f2',
            '1E_m 2E_m (x) 1E_n 2E_n, a vector and a spinor factor, m > n: 1E_(m-n) 2E_(m-n) |1> = e1 f2, |2> = -e2 f1; 1E_(m+n) 2E_(m+n) |1> = e1 f1, |2> = e2 f2',
            '1E_m 2E_m (x) 1E_n 2E_n, a vector and a spinor factor, m < n: 1E_(n-m) 2E_(n-m) |1> = e2 f1, |2> = e1 f2; 1E_(m+n) 2E_(m+n) |1> = e1 f1, |2> = e2 f2',
            '1E_m 2E_m (x) 1E_n 2E_n, two spinor factors, m > n: 1E_(m-n) 2E_(m-n) |1> = e1 f2, |2> = -e2 f1; 1E_(m+n) 2E_(m+n) |1> = e1 f1, |2> = e2 f2',
            '1E_m 2E_m (x) 1E_n 2E_n, two spinor factors, m == n: A (kappa 1, exchange-symmetric) |1> = (i e1 f2 + i e2 f1)/sqrt2; A (kappa 2, exchange-antisymmetric) |1> = (e1 f2 - e2 f1)/sqrt2; 1E_2n 2E_2n |1> = e1 f1, |2> = e2 f2',
            '1E_m 2E_m (x) 1E_n 2E_n, two spinor factors, m < n: 1E_(n-m) 2E_(n-m) |1> = e2 f1, |2> = -e1 f2; 1E_(m+n) 2E_(m+n) |1> = e1 f1, |2> = e2 f2'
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
                }
            }
        ],
        'classes': [{'component': 'Cphi', 't0': [0, 1], 't1': [1, 1]}],
        'rows': [['1Eh', '2Eh']]
    },
    'corepresentations': [{'case': 'c', 'family': '1Eh', 'index': 'n', 'partner': '2Eh'}],
    'domain': 'continuous',
    'fusion': {
        'condition_grammar': ['always', 'm == n', 'm != n', 'm > n', 'm < n'],
        'corepresentations': ['A', '1E', '1Eh'],
        'index_grammar': ['m', 'n', 'm+n', 'm-n', 'n-m', '|m-n|', '2n'],
        'index_symbols': {'a': 'm', 'b': 'n', 'square': 'n'},
        'kind': 'family-law',
        'rules': [
            {
                'a': {'corepresentation': 'A'},
                'b': {'corepresentation': '1Eh', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Eh', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1E', 'index': 'm'},
                'b': {'corepresentation': '1Eh', 'index': 'n'},
                'condition': 'always',
                'terms': [
                    {'corepresentation': '1Eh', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': '1Eh', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': '1Eh', 'index': 'm'},
                'b': {'corepresentation': '1Eh', 'index': 'n'},
                'condition': 'm != n',
                'terms': [
                    {'corepresentation': '1E', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': '1E', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': '1Eh', 'index': 'm'},
                'b': {'corepresentation': '1Eh', 'index': 'n'},
                'condition': 'm == n',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E', 'index': '2n', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2Cinf#',
        'abstract_type': 'magnetic/Cinf-1p#/group/abstract_type',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/Cinf-1p#',
        'gap_smallgroup_id': 'double/2Cinf#/group/gap_smallgroup_id',
        'hermann_mauguin': "^dinf1'",
        'magnetic_type': 'II',
        'normalizer': {'index': 4, 'symbol': "2D_infh1'"},
        'symbol': "2C_inf1'",
        'symmetry_number': 'rotation/Cinf#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {
                    'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                    'degree': 2
                }
            ],
            'ring': 'double/2Cinf#/invariants/binary'
        },
        'molien': 'double/2Cinf#/invariants/molien',
        'two_vectors': 'magnetic/Cinf-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/Cinf-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'condition_grammar': ['always', 'J even', 'J odd', 'J < 2n', 'J >= 2n'],
        'families': [
            {
                'case': 'c',
                'family': '1Eh',
                'from': '1/2',
                'index': 'n',
                'kramers': True,
                'rules': {
                    'electric': [{'condition': 'always', 'count': 1}],
                    'electric-toroidal': [{'condition': 'always', 'count': 1}],
                    'magnetic': [{'condition': 'J < 2n', 'count': 1}, {'condition': 'J >= 2n', 'count': 3}],
                    'magnetic-toroidal': [{'condition': 'J < 2n', 'count': 1}, {'condition': 'J >= 2n', 'count': 3}]
                }
            }
        ],
        'file': 'data/level_couplings/2Cinf-1p.json.gz',
        'levels': [
            {
                'alias': 'Omega = 1/2',
                'blocks': ['1Eh', '2Eh'],
                'case': 'c',
                'dimension': 2,
                'index': '1/2',
                'kramers': True,
                'level': '1Eh',
                'operators': {
                    'even': [{'corepresentation': 'A', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': '1E', 'index': '1', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [1, 3, 3, 3, 3]},
                    'magnetic-toroidal': {'count': [1, 3, 3, 3, 3]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1], 'numerator': [1]},
                    'magnetic': {'denominator': [1], 'numerator': [1, 2]},
                    'magnetic-toroidal': {'denominator': [1], 'numerator': [1, 2]}
                }
            },
            {
                'alias': 'Omega = 3/2',
                'blocks': ['1Eh', '2Eh'],
                'case': 'c',
                'dimension': 2,
                'index': '3/2',
                'kramers': True,
                'level': '1Eh',
                'operators': {
                    'even': [{'corepresentation': 'A', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': '1E', 'index': '3', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [1, 1, 1, 3, 3]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 3, 3]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1], 'numerator': [1]},
                    'magnetic': {'denominator': [1], 'numerator': [1, 0, 0, 2]},
                    'magnetic-toroidal': {'denominator': [1], 'numerator': [1, 0, 0, 2]}
                }
            },
            {
                'alias': 'Omega = 5/2',
                'blocks': ['1Eh', '2Eh'],
                'case': 'c',
                'dimension': 2,
                'index': '5/2',
                'kramers': True,
                'level': '1Eh',
                'operators': {
                    'even': [{'corepresentation': 'A', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': '1E', 'index': '5', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1], 'numerator': [1]},
                    'magnetic': {'denominator': [1], 'numerator': [1, 0, 0, 0, 0, 2]},
                    'magnetic-toroidal': {'denominator': [1], 'numerator': [1, 0, 0, 0, 0, 2]}
                }
            },
            {
                'alias': 'Omega = 7/2',
                'blocks': ['1Eh', '2Eh'],
                'case': 'c',
                'dimension': 2,
                'index': '7/2',
                'kramers': True,
                'level': '1Eh',
                'operators': {
                    'even': [{'corepresentation': 'A', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': '1E', 'index': '7', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1], 'numerator': [1]},
                    'magnetic': {'denominator': [1], 'numerator': [1, 0, 0, 0, 0, 0, 0, 2]},
                    'magnetic-toroidal': {'denominator': [1], 'numerator': [1, 0, 0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'even': [{'corepresentation': 'A', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': '1E', 'index': '1', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [1, 3, 3, 3, 3]},
                    'magnetic-toroidal': {'count': [1, 3, 3, 3, 3]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1], 'numerator': [1]},
                    'magnetic': {'denominator': [1], 'numerator': [1, 2]},
                    'magnetic-toroidal': {'denominator': [1], 'numerator': [1, 2]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A', 'multiplicity': 2},
                        {'corepresentation': '1E', 'index': '1', 'multiplicity': 1},
                        {'corepresentation': '1E', 'index': '2', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A', 'multiplicity': 2},
                        {'corepresentation': '1E', 'index': '1', 'multiplicity': 2},
                        {'corepresentation': '1E', 'index': '2', 'multiplicity': 1},
                        {'corepresentation': '1E', 'index': '3', 'multiplicity': 1}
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
                    'electric': {'count': [2, 4, 6, 6, 6]},
                    'electric-toroidal': {'count': [2, 4, 6, 6, 6]},
                    'magnetic': {'count': [2, 6, 8, 10, 10]},
                    'magnetic-toroidal': {'count': [2, 6, 8, 10, 10]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [2, 2, 2]},
                    'electric-toroidal': {'denominator': [1], 'numerator': [2, 2, 2]},
                    'magnetic': {'denominator': [1], 'numerator': [2, 4, 2, 2]},
                    'magnetic-toroidal': {'denominator': [1], 'numerator': [2, 4, 2, 2]}
                }
            }
        ],
        'symbols': {'index': 'n', 'rank': 'J'}
    },
    'schema': 'point-group-atlas/magnetic-double/group-continuous/1',
    'spin_orbitals': 'double/2Cinf#/spin_orbitals',
    'subduction_corepresentations': {
        'g': [
            [{'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1}],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(7,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(9,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(11,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(13,2), 'multiplicity': 1}
            ]
        ],
        'rule': "D^(J,p) | 2C_inf1' = sum_{n=1/2..J} 1E_n 2E_n   [independent of p]",
        'twoJ_max': 13,
        'u': [
            [{'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1}],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(7,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(9,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(11,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(13,2), 'multiplicity': 1}
            ]
        ]
    },
    'subgroup_classes': {
        'classes': 'magnetic/Cinf-1p#/subgroup_classes',
        'continuous': [{'preimage': 'double/2Cinf#', 'sections': []}],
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
            {'preimage': 'magnetic-double/2C12-C6#', 'sections': []}
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1Eh',
            'index': 'n',
            'symmetrized_cube': [
                {'corepresentation': '1Eh', 'index': 'n', 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': '3n', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E', 'index': '2n', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2Cinf#/character_functions/irrep_families',
    'vector_corepresentations': 'magnetic/Cinf-1p#/corepresentations',
    'vector_products': 'magnetic/Cinf-1p#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 7, '1,2': 12, '1,3': 16, '2,1': 4, '2,2': 8, '3,1': 16},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 4, '1,3': 16, '2,1': 12, '2,2': 8, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1/2',
            'level': '1Eh',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 3]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 3]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 6, '1,3': 10, '2,1': 4, '2,2': 8, '3,1': 10},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 6, '1,3': 6, '2,1': 6, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 6, '1,3': 6, '2,1': 6, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 10, '2,1': 6, '2,2': 8, '3,1': 10},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '3/2',
            'level': '1Eh',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 2]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 2]}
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
            'index': '5/2',
            'level': '1Eh',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 2]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 2]}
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
            'index': '7/2',
            'level': '1Eh',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 2]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 7, '1,2': 12, '1,3': 16, '2,1': 4, '2,2': 8, '3,1': 16},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 4, '1,3': 16, '2,1': 12, '2,2': 8, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 3]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 3]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 16, '1,2': 30, '1,3': 44, '2,1': 20, '2,2': 38, '3,1': 44},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 30, '1,3': 30, '2,1': 30, '2,2': 38, '3,1': 30},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 12, '1,2': 30, '1,3': 30, '2,1': 30, '2,2': 38, '3,1': 30},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 16, '1,2': 20, '1,3': 44, '2,1': 30, '2,2': 38, '3,1': 44},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [2, 2, 2]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [2, 6, 4, 4]},
                'polar_even': {'denominator': [1, 2], 'numerator': [2, 2, 2]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [2, 6, 4, 4]}
            }
        }
    ]
}
