# 2Dinfh-Cinfv (2D_infh(C_infv)): data/json/2Dinfh-Cinfv.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_components': [
        {
            'component': 'c2p',
            'inverse': {'component': 'c2p', 'same': True},
            'square': {'component': 'Cphi', 'turn': [0, 1]}
        },
        {
            'component': 'iCphi',
            'inverse': {'component': 'iCphi', 't_multiplier': -1, 't_offset': [1, 1]},
            'square': {'component': 'Cphi', 't_multiplier': 2, 't_offset': [1, 1]}
        }
    ],
    'class_space': 'double/2Cinfv#/character_functions/class_space',
    'clebsch_gordan': {
        'corepresentations': ['A1', 'A2', 'E', 'Eh'],
        'group': '2D_infh(C_infv)',
        'kind': 'family-law',
        'products': [
            {
                'a': {'corepresentation': 'A1'},
                'b': {'corepresentation': 'Eh', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eh', 'index': 'n'},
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
                'a': {'corepresentation': 'A2'},
                'b': {'corepresentation': 'Eh', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eh', 'index': 'n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'E', 'index': 'm'},
                'b': {'corepresentation': 'Eh', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eh', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eh', 'index': 'm+n'},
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
                'a': {'corepresentation': 'E', 'index': 'm'},
                'b': {'corepresentation': 'Eh', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eh', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Eh', 'index': 'm+n'},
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
                'a': {'corepresentation': 'Eh', 'index': 'm'},
                'b': {'corepresentation': 'Eh', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'E', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'E', 'index': 'm+n'},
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
                'a': {'corepresentation': 'Eh', 'index': 'm'},
                'b': {'corepresentation': 'Eh', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': {'corepresentation': 'A1'},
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
                        'c': {'corepresentation': 'A2'},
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
                        'c': {'corepresentation': 'E', 'index': '2n'},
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
                'a': {'corepresentation': 'Eh', 'index': 'm'},
                'b': {'corepresentation': 'Eh', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'E', 'index': 'n-m'},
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
                        'c': {'corepresentation': 'E', 'index': 'm+n'},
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
            'A_1 (x) E_n, a vector and a spinor factor: E_n |1> = e1 f1, |2> = e1 f2',
            'A_2 (x) E_n, a vector and a spinor factor: E_n |1> = e1 f1, |2> = -e1 f2',
            'E_m (x) E_n, a vector and a spinor factor, m > n: E_(m-n) |1> = i e1 f2, |2> = -i e2 f1; E_(m+n) |1> = e1 f1, |2> = e2 f2',
            'E_m (x) E_n, a vector and a spinor factor, m < n: E_(n-m) |1> = e2 f1, |2> = e1 f2; E_(m+n) |1> = e1 f1, |2> = e2 f2',
            'E_m (x) E_n, two spinor factors, m > n: E_(m-n) |1> = i e1 f2, |2> = -i e2 f1; E_(m+n) |1> = e1 f1, |2> = e2 f2',
            'E_m (x) E_n, two spinor factors, m == n: A_1 |1> = (i e1 f2 - i e2 f1)/sqrt2; A_2 |1> = (i e1 f2 + i e2 f1)/sqrt2; E_2n |1> = e1 f1, |2> = e2 f2',
            'E_m (x) E_n, two spinor factors, m < n: E_(n-m) |1> = i e2 f1, |2> = -i e1 f2; E_(m+n) |1> = e1 f1, |2> = e2 f2'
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
                'sv': {'f': 'trig', 'terms': [], 'var': 'psi'}
            }
        ],
        'classes': [{'component': 'Cphi', 't0': [0, 1], 't1': [1, 1]}, {'component': 'sv'}],
        'rows': [['Eh']]
    },
    'corepresentations': [
        {
            'N': {'diag': ['1', '-1'], 'form': 'diagonal'},
            'case': 'a',
            'family': 'Eh',
            'index': 'n',
            'indicator': {
                'integral': [
                    {
                        'chi': {
                            'f': 'trig',
                            'terms': [
                                {
                                    'cos': Rational(2,1),
                                    'harmonic': {'coefficient': 0, 'constant': 0},
                                    'sin': Rational(0,1)
                                }
                            ],
                            'var': 'psi'
                        },
                        'component': 'c2p',
                        'mass': [1, 2]
                    },
                    {
                        'chi': {
                            'f': 'trig',
                            'terms': [
                                {
                                    'cos': Rational(-2,1),
                                    'harmonic': {'coefficient': 4, 'constant': 0, 'index_symbol': 'n'},
                                    'sin': Rational(0,1)
                                }
                            ],
                            'var': 'psi'
                        },
                        'component': 'iCphi',
                        'mass': [1, 2]
                    }
                ],
                'value': 1
            }
        }
    ],
    'domain': 'continuous',
    'frame': 'magnetic/Dinfh-Cinfv#/frame',
    'fusion': {
        'condition_grammar': ['always', 'm == n', 'm != n', 'm > n', 'm < n'],
        'corepresentations': ['A1', 'A2', 'E', 'Eh'],
        'index_grammar': ['m', 'n', 'm+n', 'm-n', 'n-m', '|m-n|', '2n'],
        'index_symbols': {'a': 'm', 'b': 'n', 'square': 'n'},
        'kind': 'family-law',
        'rules': [
            {
                'a': {'corepresentation': 'A1'},
                'b': {'corepresentation': 'Eh', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Eh', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A2'},
                'b': {'corepresentation': 'Eh', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': 'Eh', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'E', 'index': 'm'},
                'b': {'corepresentation': 'Eh', 'index': 'n'},
                'condition': 'always',
                'terms': [
                    {'corepresentation': 'Eh', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': 'Eh', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': 'Eh', 'index': 'm'},
                'b': {'corepresentation': 'Eh', 'index': 'n'},
                'condition': 'm != n',
                'terms': [
                    {'corepresentation': 'E', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': 'E', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': 'Eh', 'index': 'm'},
                'b': {'corepresentation': 'Eh', 'index': 'n'},
                'condition': 'm == n',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E', 'index': '2n', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2Dinfh#',
        'H': 'double/2Cinfv#',
        'abstract_type': 'Pin^-(2) o Z_4',
        'centralizer': {
            'normalizer_index': {'reason': 'continuous-group', 'value': None},
            'symbol': "2C_i1'"
        },
        'cover_of': 'magnetic/Dinfh-Cinfv#',
        'gap_smallgroup_id': 'double/2Dinfh#/group/gap_smallgroup_id',
        'hermann_mauguin': "^dinf/m'm",
        'magnetic_type': 'III',
        'normalizer': {'index': 2, 'symbol': "2D_infh1'"},
        'subgroup': 'double/2Dinfh#/subduction_subgroups/continuous/2',
        'symbol': '2D_infh(C_infv)',
        'symmetry_number': 'rotation/Dinfh#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [{'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4}],
            'ring': 'double/2Cinfv#/invariants/binary'
        },
        'molien': {'families': 'double/2Cinfv#/invariants/molien/families', 'levels': []},
        'two_vectors': 'magnetic/Dinfh-Cinfv#/invariants/two_vectors',
        'vector_pairs': 'magnetic/Dinfh-Cinfv#/invariants/vector_pairs'
    },
    'level_couplings': {
        'condition_grammar': ['always', 'J even', 'J odd', 'J < 2n', 'J >= 2n'],
        'families': [
            {
                'case': 'a',
                'family': 'Eh',
                'from': '1/2',
                'index': 'n',
                'kramers': True,
                'rules': {
                    'electric': [
                        {'condition': 'J even', 'count': 1},
                        {'condition': 'J odd, J < 2n', 'count': 0},
                        {'condition': 'J odd, J >= 2n', 'count': 1}
                    ],
                    'electric-toroidal': [
                        {'condition': 'J even, J < 2n', 'count': 1},
                        {'condition': 'J even, J >= 2n', 'count': 2},
                        {'condition': 'J odd', 'count': 0}
                    ],
                    'magnetic': [
                        {'condition': 'J even', 'count': 0},
                        {'condition': 'J odd, J < 2n', 'count': 1},
                        {'condition': 'J odd, J >= 2n', 'count': 2}
                    ],
                    'magnetic-toroidal': [
                        {'condition': 'J even, J < 2n', 'count': 0},
                        {'condition': 'J even, J >= 2n', 'count': 1},
                        {'condition': 'J odd', 'count': 1}
                    ]
                }
            }
        ],
        'file': 'data/level_couplings/2Dinfh-Cinfv.json.gz',
        'levels': [
            {
                'alias': 'Omega = 1/2',
                'case': 'a',
                'dimension': 2,
                'index': '1/2',
                'kramers': True,
                'level': 'Eh',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'A1u', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'Eu', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [0, 2],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 0, 2, 0, 2]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [1, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 2]},
                    'magnetic-toroidal': {'denominator': [1], 'numerator': [0, 1]}
                }
            },
            {
                'alias': 'Omega = 3/2',
                'case': 'a',
                'dimension': 2,
                'index': '3/2',
                'kramers': True,
                'level': 'Eh',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'A1u', 'multiplicity': 1},
                        {'index': '3', 'irrep': 'Eu', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'electric-toroidal': [0, 2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 0, 1, 0, 2]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 1, 0, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [1, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 1, 0, 0, 1]}
                }
            },
            {
                'alias': 'Omega = 5/2',
                'case': 'a',
                'dimension': 2,
                'index': '5/2',
                'kramers': True,
                'level': 'Eh',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'A1u', 'multiplicity': 1},
                        {'index': '5', 'irrep': 'Eu', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'electric-toroidal': [0, 2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [1, 0, 1, 0, 1]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 1, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 0, 1]}
                }
            },
            {
                'alias': 'Omega = 7/2',
                'case': 'a',
                'dimension': 2,
                'index': '7/2',
                'kramers': True,
                'level': 'Eh',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'A1u', 'multiplicity': 1},
                        {'index': '7', 'irrep': 'Eu', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'electric-toroidal': [0, 2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [1, 0, 1, 0, 1]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 1, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'A1u', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'Eu', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [0, 2],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 0, 2, 0, 2]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [1, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 2]},
                    'magnetic-toroidal': {'denominator': [1], 'numerator': [0, 1]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 2},
                        {'index': '1', 'irrep': 'Eg', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'Eg', 'multiplicity': 1},
                        {'irrep': 'A1u', 'multiplicity': 2},
                        {'index': '1', 'irrep': 'Eu', 'multiplicity': 2},
                        {'index': '2', 'irrep': 'Eu', 'multiplicity': 1},
                        {'index': '3', 'irrep': 'Eu', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 6,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 2, 4, 4, 4]},
                    'electric-toroidal': {'count': [2, 1, 5, 2, 6]},
                    'magnetic': {'count': [0, 4, 2, 6, 2]},
                    'magnetic-toroidal': {'count': [0, 3, 3, 4, 4]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [2, 0, 2]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [2, 1, 3, 1, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 4, 2, 2]},
                    'magnetic-toroidal': {'denominator': [1], 'numerator': [0, 3, 0, 1]}
                }
            }
        ],
        'symbols': {'index': 'n', 'rank': 'J'}
    },
    'level_operators': [
        {
            'corepresentation': 'Eh',
            'index': 'n',
            'terms': [
                {'irrep': 'A1g', 'multiplicity': 1},
                {'irrep': 'A1u', 'multiplicity': 1},
                {'index': '2n', 'irrep': 'Eu', 'multiplicity': 1}
            ]
        }
    ],
    'representative': {'component': 'c2p', 'turn': [0, 1]},
    'schema': 'point-group-atlas/magnetic-double/group-continuous/1',
    'signs': [
        {'component': 'Cphi', 'sign': 1},
        {'component': 'c2p', 'sign': -1},
        {'component': 'iCphi', 'sign': -1},
        {'component': 'sv', 'sign': 1}
    ],
    'spin_orbitals': 'double/2Dinfh#/spin_orbitals',
    'splitting': [
        {
            'blocks': [
                {
                    'cases': [
                        {
                            'N': Rational(1,1),
                            'condition': 'n - 1/2 even',
                            'partners': [
                                {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]},
                                {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                            ]
                        },
                        {
                            'N': Rational(1,1),
                            'condition': 'n - 1/2 odd',
                            'partners': [
                                {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]},
                                {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                            ]
                        }
                    ],
                    'copy': 1,
                    'corepresentation': 'Eh',
                    'index': 'n'
                }
            ],
            'index': 'n',
            'irrep': 'Ehg',
            'terms': [{'corepresentation': 'Eh', 'index': 'n', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'cases': [
                        {
                            'N': Rational(1,1),
                            'condition': 'n - 1/2 even',
                            'partners': [
                                {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]},
                                {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                            ]
                        },
                        {
                            'N': Rational(1,1),
                            'condition': 'n - 1/2 odd',
                            'partners': [
                                {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]},
                                {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                            ]
                        }
                    ],
                    'copy': 1,
                    'corepresentation': 'Eh',
                    'index': 'n'
                }
            ],
            'index': 'n',
            'irrep': 'Ehu',
            'terms': [{'corepresentation': 'Eh', 'index': 'n', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 10,
            'blocks': [
                {
                    'corepresentation': 'Eh',
                    'dim': 2,
                    'from': {'index': '1/2', 'irrep': 'Ehg', 'kappa': 1},
                    'index': '1/2',
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'Eh',
                    'dim': 2,
                    'from': {'index': '1/2', 'irrep': 'Ehg', 'kappa': 1},
                    'index': '1/2',
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'Eh',
                    'dim': 2,
                    'from': {'index': '3/2', 'irrep': 'Ehg', 'kappa': 1},
                    'index': '3/2',
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'Eh',
                    'dim': 2,
                    'from': {'index': '1/2', 'irrep': 'Ehg', 'kappa': 1},
                    'index': '1/2',
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'Eh',
                    'dim': 2,
                    'from': {'index': '3/2', 'irrep': 'Ehg', 'kappa': 1},
                    'index': '3/2',
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'Eh',
                    'dim': 2,
                    'from': {'index': '5/2', 'irrep': 'Ehg', 'kappa': 1},
                    'index': '5/2',
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'Eh',
                    'dim': 2,
                    'from': {'index': '1/2', 'irrep': 'Ehg', 'kappa': 1},
                    'index': '1/2',
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'Eh',
                    'dim': 2,
                    'from': {'index': '3/2', 'irrep': 'Ehg', 'kappa': 1},
                    'index': '3/2',
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'Eh',
                    'dim': 2,
                    'from': {'index': '5/2', 'irrep': 'Ehg', 'kappa': 1},
                    'index': '5/2',
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'Eh',
                    'dim': 2,
                    'from': {'index': '7/2', 'irrep': 'Ehg', 'kappa': 1},
                    'index': '7/2',
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 7}],
                            'mu': 2
                        }
                    ]
                }
            ],
            'twoJ_max': 7,
            'twoJ_min': 1,
            'vector_count': 20
        },
        'from': 'double/2Dinfh#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            [{'corepresentation': 'Eh', 'index': Rational(1,2), 'multiplicity': 1}],
            [
                {'corepresentation': 'Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(3,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(5,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(7,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(9,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(11,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(13,2), 'multiplicity': 1}
            ]
        ],
        'rule': 'D^(J,p) | 2D_infh(C_infv) = sum_{n=1/2..J} E_n   [independent of p]',
        'twoJ_max': 13,
        'u': [
            [{'corepresentation': 'Eh', 'index': Rational(1,2), 'multiplicity': 1}],
            [
                {'corepresentation': 'Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(3,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(5,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(7,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(9,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(11,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': Rational(13,2), 'multiplicity': 1}
            ]
        ]
    },
    'subgroup_classes': {
        'classes': 'magnetic/Dinfh-Cinfv#/subgroup_classes',
        'continuous': [
            {'preimage': 'double/2Cinf#', 'sections': []},
            {'preimage': 'magnetic-double/2Cinfh-Cinf#', 'sections': []},
            {'preimage': 'double/2Cinfv#', 'sections': []},
            {'preimage': 'magnetic-double/2Dinf-Cinf#', 'sections': []}
        ],
        'finite': [
            {'preimage': 'double/2C1#', 'sections': ['double/C1#']},
            {'preimage': 'double/2C2#', 'sections': []},
            {'preimage': 'double/2C3#', 'sections': ['double/C3#']},
            {'preimage': 'double/2C4#', 'sections': []},
            {'preimage': 'double/2C5#', 'sections': ['double/C5#']},
            {'preimage': 'double/2C6#', 'sections': []},
            {'preimage': 'double/2C7#', 'sections': ['double/C7#']},
            {'preimage': 'double/2C8#', 'sections': []},
            {'preimage': 'double/2C9#', 'sections': ['double/C9#']},
            {'preimage': 'double/2C10#', 'sections': []},
            {'preimage': 'double/2C11#', 'sections': ['double/C11#']},
            {'preimage': 'double/2C12#', 'sections': []},
            {'preimage': 'magnetic-double/2S2-C1#', 'sections': []},
            {'preimage': 'magnetic-double/2S4-C2#', 'sections': []},
            {'preimage': 'magnetic-double/2S6-C3#', 'sections': []},
            {'preimage': 'magnetic-double/2S8-C4#', 'sections': []},
            {'preimage': 'magnetic-double/2S10-C5#', 'sections': []},
            {'preimage': 'magnetic-double/2S12-C6#', 'sections': []},
            {'preimage': 'magnetic-double/2S14-C7#', 'sections': []},
            {'preimage': 'magnetic-double/2S16-C8#', 'sections': []},
            {'preimage': 'magnetic-double/2S18-C9#', 'sections': []},
            {'preimage': 'magnetic-double/2S20-C10#', 'sections': []},
            {'preimage': 'magnetic-double/2S22-C11#', 'sections': []},
            {'preimage': 'magnetic-double/2S24-C12#', 'sections': []},
            {'preimage': 'magnetic-double/2C1h-C1#', 'sections': ['magnetic-double/C1h-C1#']},
            {'preimage': 'magnetic-double/2C2h-C2#', 'sections': []},
            {'preimage': 'magnetic-double/2C3h-C3#', 'sections': ['magnetic-double/C3h-C3#']},
            {'preimage': 'magnetic-double/2C4h-C4#', 'sections': []},
            {'preimage': 'magnetic-double/2C5h-C5#', 'sections': ['magnetic-double/C5h-C5#']},
            {'preimage': 'magnetic-double/2C6h-C6#', 'sections': []},
            {'preimage': 'magnetic-double/2C7h-C7#', 'sections': ['magnetic-double/C7h-C7#']},
            {'preimage': 'magnetic-double/2C8h-C8#', 'sections': []},
            {'preimage': 'magnetic-double/2C9h-C9#', 'sections': ['magnetic-double/C9h-C9#']},
            {'preimage': 'magnetic-double/2C10h-C10#', 'sections': []},
            {
                'preimage': 'magnetic-double/2C11h-C11#',
                'sections': ['magnetic-double/C11h-C11#']
            },
            {'preimage': 'magnetic-double/2C12h-C12#', 'sections': []},
            {'preimage': 'double/2C1v#', 'sections': []},
            {'preimage': 'double/2C2v#', 'sections': []},
            {'preimage': 'double/2C3v#', 'sections': []},
            {'preimage': 'double/2C4v#', 'sections': []},
            {'preimage': 'double/2C5v#', 'sections': []},
            {'preimage': 'double/2C6v#', 'sections': []},
            {'preimage': 'double/2C7v#', 'sections': []},
            {'preimage': 'double/2C8v#', 'sections': []},
            {'preimage': 'double/2C9v#', 'sections': []},
            {'preimage': 'double/2C10v#', 'sections': []},
            {'preimage': 'double/2C11v#', 'sections': []},
            {'preimage': 'double/2C12v#', 'sections': []},
            {'preimage': 'magnetic-double/2D1-C1#', 'sections': ['magnetic-double/D1-C1#']},
            {'preimage': 'magnetic-double/2D2-C2#', 'sections': []},
            {'preimage': 'magnetic-double/2D3-C3#', 'sections': ['magnetic-double/D3-C3#']},
            {'preimage': 'magnetic-double/2D4-C4#', 'sections': []},
            {'preimage': 'magnetic-double/2D5-C5#', 'sections': ['magnetic-double/D5-C5#']},
            {'preimage': 'magnetic-double/2D6-C6#', 'sections': []},
            {'preimage': 'magnetic-double/2D7-C7#', 'sections': ['magnetic-double/D7-C7#']},
            {'preimage': 'magnetic-double/2D8-C8#', 'sections': []},
            {'preimage': 'magnetic-double/2D9-C9#', 'sections': ['magnetic-double/D9-C9#']},
            {'preimage': 'magnetic-double/2D10-C10#', 'sections': []},
            {
                'preimage': 'magnetic-double/2D11-C11#',
                'sections': ['magnetic-double/D11-C11#']
            },
            {'preimage': 'magnetic-double/2D12-C12#', 'sections': []},
            {'preimage': 'magnetic-double/2D1h-C1v#', 'sections': []},
            {'preimage': 'magnetic-double/2D2h-C2v#', 'sections': []},
            {'preimage': 'magnetic-double/2D3h-C3v#', 'sections': []},
            {'preimage': 'magnetic-double/2D4h-C4v#', 'sections': []},
            {'preimage': 'magnetic-double/2D5h-C5v#', 'sections': []},
            {'preimage': 'magnetic-double/2D6h-C6v#', 'sections': []},
            {'preimage': 'magnetic-double/2D7h-C7v#', 'sections': []},
            {'preimage': 'magnetic-double/2D8h-C8v#', 'sections': []},
            {'preimage': 'magnetic-double/2D9h-C9v#', 'sections': []},
            {'preimage': 'magnetic-double/2D10h-C10v#', 'sections': []},
            {'preimage': 'magnetic-double/2D11h-C11v#', 'sections': []},
            {'preimage': 'magnetic-double/2D12h-C12v#', 'sections': []},
            {'preimage': 'magnetic-double/2D1d-C1v#', 'sections': []},
            {'preimage': 'magnetic-double/2D2d-C2v#', 'sections': []},
            {'preimage': 'magnetic-double/2D3d-C3v#', 'sections': []},
            {'preimage': 'magnetic-double/2D4d-C4v#', 'sections': []},
            {'preimage': 'magnetic-double/2D5d-C5v#', 'sections': []},
            {'preimage': 'magnetic-double/2D6d-C6v#', 'sections': []},
            {'preimage': 'magnetic-double/2D7d-C7v#', 'sections': []},
            {'preimage': 'magnetic-double/2D8d-C8v#', 'sections': []},
            {'preimage': 'magnetic-double/2D9d-C9v#', 'sections': []},
            {'preimage': 'magnetic-double/2D10d-C10v#', 'sections': []},
            {'preimage': 'magnetic-double/2D11d-C11v#', 'sections': []},
            {'preimage': 'magnetic-double/2D12d-C12v#', 'sections': []}
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'Eh',
            'index': 'n',
            'symmetrized_cube': [
                {'corepresentation': 'Eh', 'index': 'n', 'multiplicity': 1},
                {'corepresentation': 'Eh', 'index': '3n', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E', 'index': '2n', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2Cinfv#/character_functions/irrep_families',
    'vector_corepresentations': 'magnetic/Dinfh-Cinfv#/corepresentations',
    'vector_products': 'magnetic/Dinfh-Cinfv#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 7, '1,3': 2, '2,1': 5, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 3, '1,3': 9, '2,1': 7, '2,2': 6, '3,1': 9},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 7, '2,1': 3, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1/2',
            'level': 'Eh',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 2]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 4, '1,3': 2, '2,1': 2, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 4, '2,1': 4, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 6, '2,1': 4, '2,2': 6, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '3/2',
            'level': 'Eh',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 1]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '5/2',
            'level': 'Eh',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '7/2',
            'level': 'Eh',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 7, '1,3': 2, '2,1': 5, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 3, '1,3': 9, '2,1': 7, '2,2': 6, '3,1': 9},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 7, '2,1': 3, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 2]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 5, '1,2': 17, '1,3': 13, '2,1': 13, '2,2': 23, '3,1': 13},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 17, '1,3': 17, '2,1': 17, '2,2': 23, '3,1': 17},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 9, '1,2': 12, '1,3': 24, '2,1': 17, '2,2': 23, '3,1': 24},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 13, '1,3': 20, '2,1': 12, '2,2': 23, '3,1': 20},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [2, 1, 2, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [2, 4, 2, 2]},
                'polar_even': {'denominator': [1, 2], 'numerator': [2, 0, 2]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [2, 1, 1]}
            }
        }
    ]
}
