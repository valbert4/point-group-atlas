# 2Cinfv-Cinf (2C_infv(C_inf)): data/json/2Cinfv-Cinf.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_components': [
        {
            'component': 'sv',
            'inverse': {'component': 'sv', 'same': True},
            'square': {'component': 'Cphi', 'turn': [0, 1]}
        }
    ],
    'class_space': 'double/2Cinf#/character_functions/class_space',
    'clebsch_gordan': {
        'corepresentations': ['A', '1E', '2E', '1Eh', '2Eh'],
        'group': '2C_infv(C_inf)',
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
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'A'},
                'b': {'corepresentation': '2Eh', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eh', 'index': 'n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1E', 'index': 'm'},
                'b': {'corepresentation': '1Eh', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eh', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1E', 'index': 'm'},
                'b': {'corepresentation': '2Eh', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eh', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1E', 'index': 'm'},
                'b': {'corepresentation': '2Eh', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eh', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2E', 'index': 'm'},
                'b': {'corepresentation': '1Eh', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eh', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2E', 'index': 'm'},
                'b': {'corepresentation': '1Eh', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eh', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2E', 'index': 'm'},
                'b': {'corepresentation': '2Eh', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eh', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eh', 'index': 'm'},
                'b': {'corepresentation': '1Eh', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1E', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eh', 'index': 'm'},
                'b': {'corepresentation': '2Eh', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1E', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eh', 'index': 'm'},
                'b': {'corepresentation': '2Eh', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'A'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eh', 'index': 'm'},
                'b': {'corepresentation': '2Eh', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2E', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Eh', 'index': 'm'},
                'b': {'corepresentation': '2Eh', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2E', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            }
        ],
        'rules': [
            "e1, e2 and f1, f2: the bases of the two factors in the stored form (the rotation-diagonal basis of volume I's section 9 for a vector family, the kets of volume II's section 26.1 for a spinor family of its section 29.2, or the two irreps of a pair), the kinds of the factors named after the product (a vector and a spinor factor, or two spinor factors); |1>, |2>: the partners of the result, C = E/sqrt(N) (section 38)",
            'every block satisfies (D1(h) (x) D2(h)) C = C D(h) for h in 2H and (U1 (x) U2) C = C* U for the representative, U = N in case (a); its rows and coefficients are the same at every index pair of its condition',
            'the rule of section 38: in a square the exchange-symmetric copies first, then the antisymmetric ones; otherwise row order; at multiplicity 1 the first nonzero entry of column 1 has a positive real part or is i times a positive number (case a), or is positive (case c)',
            'A (x) 1E_n, a vector and a spinor factor: 1E_n |1> = e1 f1',
            'A (x) 2E_n, a vector and a spinor factor: 2E_n |1> = e1 f1',
            '1E_m (x) 1E_n, a vector and a spinor factor: 1E_(m+n) |1> = e1 f1',
            '1E_m (x) 2E_n, a vector and a spinor factor, m > n: 1E_(m-n) |1> = e1 f1',
            '1E_m (x) 2E_n, a vector and a spinor factor, m < n: 2E_(n-m) |1> = e1 f1',
            '2E_m (x) 1E_n, a vector and a spinor factor, m > n: 2E_(m-n) |1> = e1 f1',
            '2E_m (x) 1E_n, a vector and a spinor factor, m < n: 1E_(n-m) |1> = e1 f1',
            '2E_m (x) 2E_n, a vector and a spinor factor: 2E_(m+n) |1> = e1 f1',
            '1E_m (x) 1E_n, two spinor factors: 1E_(m+n) |1> = e1 f1',
            '1E_m (x) 2E_n, two spinor factors, m > n: 1E_(m-n) |1> = e1 f1',
            '1E_m (x) 2E_n, two spinor factors, m == n: A |1> = e1 f1',
            '1E_m (x) 2E_n, two spinor factors, m < n: 2E_(n-m) |1> = e1 f1',
            '2E_m (x) 2E_n, two spinor factors: 2E_(m+n) |1> = e1 f1'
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
                            'harmonic': {'coefficient': 2, 'constant': 0, 'index_symbol': 'n'},
                            'sin': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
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
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 2, 'constant': 0, 'index_symbol': 'n'},
                            'sin': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                        }
                    ],
                    'var': 'psi'
                }
            }
        ],
        'classes': [{'component': 'Cphi', 't0': [0, 1], 't1': [2, 1]}],
        'rows': [['1Eh'], ['2Eh']]
    },
    'corepresentations': [
        {
            'N': {'diag': ['1'], 'form': 'diagonal'},
            'case': 'a',
            'family': '1Eh',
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
                            'var': 'psi'
                        },
                        'component': 'sv',
                        'mass': [1, 1]
                    }
                ],
                'value': 1
            }
        },
        {
            'N': {'diag': ['1'], 'form': 'diagonal'},
            'case': 'a',
            'family': '2Eh',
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
                            'var': 'psi'
                        },
                        'component': 'sv',
                        'mass': [1, 1]
                    }
                ],
                'value': 1
            }
        }
    ],
    'domain': 'continuous',
    'frame': 'magnetic/Cinfv-Cinf#/frame',
    'fusion': {
        'condition_grammar': ['always', 'm == n', 'm != n', 'm > n', 'm < n'],
        'corepresentations': ['A', '1E', '2E', '1Eh', '2Eh'],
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
                'a': {'corepresentation': 'A'},
                'b': {'corepresentation': '2Eh', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Eh', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1E', 'index': 'm'},
                'b': {'corepresentation': '1Eh', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Eh', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1E', 'index': 'm'},
                'b': {'corepresentation': '2Eh', 'index': 'n'},
                'condition': 'm > n',
                'terms': [{'corepresentation': '1Eh', 'index': 'm-n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1E', 'index': 'm'},
                'b': {'corepresentation': '2Eh', 'index': 'n'},
                'condition': 'm < n',
                'terms': [{'corepresentation': '2Eh', 'index': 'n-m', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2E', 'index': 'm'},
                'b': {'corepresentation': '1Eh', 'index': 'n'},
                'condition': 'm > n',
                'terms': [{'corepresentation': '2Eh', 'index': 'm-n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2E', 'index': 'm'},
                'b': {'corepresentation': '1Eh', 'index': 'n'},
                'condition': 'm < n',
                'terms': [{'corepresentation': '1Eh', 'index': 'n-m', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2E', 'index': 'm'},
                'b': {'corepresentation': '2Eh', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Eh', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eh', 'index': 'm'},
                'b': {'corepresentation': '1Eh', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1E', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eh', 'index': 'm'},
                'b': {'corepresentation': '2Eh', 'index': 'n'},
                'condition': 'm > n',
                'terms': [{'corepresentation': '1E', 'index': 'm-n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eh', 'index': 'm'},
                'b': {'corepresentation': '2Eh', 'index': 'n'},
                'condition': 'm == n',
                'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eh', 'index': 'm'},
                'b': {'corepresentation': '2Eh', 'index': 'n'},
                'condition': 'm < n',
                'terms': [{'corepresentation': '2E', 'index': 'n-m', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eh', 'index': 'm'},
                'b': {'corepresentation': '2Eh', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2E', 'index': 'm+n', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'double/2Cinfv#',
        'H': 'double/2Cinf#',
        'abstract_type': 'rotation/Cinfv#/group/abstract_type',
        'centralizer': {
            'normalizer_index': {'reason': 'continuous-group', 'value': None},
            'symbol': "2C_i1'"
        },
        'cover_of': 'magnetic/Cinfv-Cinf#',
        'gap_smallgroup_id': 'double/2Cinfv#/group/gap_smallgroup_id',
        'hermann_mauguin': "^dinfm'",
        'magnetic_type': 'III',
        'normalizer': {'index': 4, 'symbol': "2D_infh1'"},
        'subgroup': 'double/2Cinfv#/subduction_subgroups/continuous/0',
        'symbol': '2C_infv(C_inf)',
        'symmetry_number': 'rotation/Cinfv#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [{'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2}],
            'ring': 'double/2Cinf#/invariants/binary'
        },
        'molien': {'families': 'double/2Cinf#/invariants/molien/families', 'levels': []},
        'two_vectors': 'magnetic/Cinfv-Cinf#/invariants/two_vectors',
        'vector_pairs': 'magnetic/Cinfv-Cinf#/invariants/vector_pairs'
    },
    'level_couplings': {
        'condition_grammar': ['always', 'J even', 'J odd', 'J < 2n', 'J >= 2n'],
        'families': [
            {
                'case': 'a',
                'family': '1Eh',
                'from': '1/2',
                'index': 'n',
                'kramers': False,
                'rules': {
                    'electric': [{'condition': 'always', 'count': 1}],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [{'condition': 'always', 'count': 1}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            },
            {
                'case': 'a',
                'family': '2Eh',
                'from': '1/2',
                'index': 'n',
                'kramers': False,
                'rules': {
                    'electric': [{'condition': 'always', 'count': 1}],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [{'condition': 'always', 'count': 1}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            }
        ],
        'file': 'data/level_couplings/2Cinfv-Cinf.json.gz',
        'levels': [
            {
                'alias': 'Omega = 1/2',
                'case': 'a',
                'dimension': 1,
                'index': '1/2',
                'kramers': False,
                'level': '1Eh',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [1], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'Omega = 3/2',
                'case': 'a',
                'dimension': 1,
                'index': '3/2',
                'kramers': False,
                'level': '1Eh',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [1], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'Omega = 5/2',
                'case': 'a',
                'dimension': 1,
                'index': '5/2',
                'kramers': False,
                'level': '1Eh',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [1], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'Omega = 7/2',
                'case': 'a',
                'dimension': 1,
                'index': '7/2',
                'kramers': False,
                'level': '1Eh',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [1], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'Omega = -1/2',
                'case': 'a',
                'dimension': 1,
                'index': '1/2',
                'kramers': False,
                'level': '2Eh',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [1], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'Omega = -3/2',
                'case': 'a',
                'dimension': 1,
                'index': '3/2',
                'kramers': False,
                'level': '2Eh',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [1], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'Omega = -5/2',
                'case': 'a',
                'dimension': 1,
                'index': '5/2',
                'kramers': False,
                'level': '2Eh',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [1], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'Omega = -7/2',
                'case': 'a',
                'dimension': 1,
                'index': '7/2',
                'kramers': False,
                'level': '2Eh',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [1], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'dimension': 2,
                'kramers': False,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 2},
                        {'index': '1', 'irrep': 'E', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 4,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 3, 3, 3, 3]},
                    'electric-toroidal': {'count': [0, 1, 1, 1, 1]},
                    'magnetic': {'count': [2, 3, 3, 3, 3]},
                    'magnetic-toroidal': {'count': [0, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [2, 1]},
                    'electric-toroidal': {'denominator': [1], 'numerator': [0, 1]},
                    'magnetic': {'denominator': [1], 'numerator': [2, 1]},
                    'magnetic-toroidal': {'denominator': [1], 'numerator': [0, 1]}
                }
            },
            {
                'dimension': 4,
                'kramers': False,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 4},
                        {'index': '1', 'irrep': 'E', 'multiplicity': 3},
                        {'index': '2', 'irrep': 'E', 'multiplicity': 2},
                        {'index': '3', 'irrep': 'E', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 10,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [4, 7, 9, 10, 10]},
                    'electric-toroidal': {'count': [0, 3, 5, 6, 6]},
                    'magnetic': {'count': [4, 7, 9, 10, 10]},
                    'magnetic-toroidal': {'count': [0, 3, 5, 6, 6]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [4, 3, 2, 1]},
                    'electric-toroidal': {'denominator': [1], 'numerator': [0, 3, 2, 1]},
                    'magnetic': {'denominator': [1], 'numerator': [4, 3, 2, 1]},
                    'magnetic-toroidal': {'denominator': [1], 'numerator': [0, 3, 2, 1]}
                }
            }
        ],
        'symbols': {'index': 'n', 'rank': 'J'}
    },
    'level_operators': [],
    'representative': {'component': 'sv', 'turn': [0, 1]},
    'schema': 'point-group-atlas/magnetic-double/group-continuous/1',
    'signs': [{'component': 'Cphi', 'sign': 1}, {'component': 'sv', 'sign': -1}],
    'spin_orbitals': 'double/2Cinfv#/spin_orbitals',
    'splitting': [
        {
            'blocks': [
                {
                    'cases': [
                        {
                            'N': Rational(1,1),
                            'condition': 'always',
                            'partners': [
                                {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]}
                            ]
                        }
                    ],
                    'copy': 1,
                    'corepresentation': '1Eh',
                    'index': 'n'
                },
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
                    'corepresentation': '2Eh',
                    'index': 'n'
                }
            ],
            'index': 'n',
            'irrep': 'Eh',
            'terms': [
                {'corepresentation': '1Eh', 'index': 'n', 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': 'n', 'multiplicity': 1}
            ]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 20,
            'blocks': [
                {
                    'corepresentation': '1Eh',
                    'dim': 1,
                    'from': {'index': '1/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '1/2',
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2Eh',
                    'dim': 1,
                    'from': {'index': '1/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '1/2',
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1Eh',
                    'dim': 1,
                    'from': {'index': '1/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '1/2',
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1Eh',
                    'dim': 1,
                    'from': {'index': '3/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '3/2',
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2Eh',
                    'dim': 1,
                    'from': {'index': '1/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '1/2',
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2Eh',
                    'dim': 1,
                    'from': {'index': '3/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '3/2',
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1Eh',
                    'dim': 1,
                    'from': {'index': '1/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '1/2',
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1Eh',
                    'dim': 1,
                    'from': {'index': '3/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '3/2',
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1Eh',
                    'dim': 1,
                    'from': {'index': '5/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '5/2',
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2Eh',
                    'dim': 1,
                    'from': {'index': '1/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '1/2',
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2Eh',
                    'dim': 1,
                    'from': {'index': '3/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '3/2',
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2Eh',
                    'dim': 1,
                    'from': {'index': '5/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '5/2',
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1Eh',
                    'dim': 1,
                    'from': {'index': '1/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '1/2',
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1Eh',
                    'dim': 1,
                    'from': {'index': '3/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '3/2',
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1Eh',
                    'dim': 1,
                    'from': {'index': '5/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '5/2',
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1Eh',
                    'dim': 1,
                    'from': {'index': '7/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '7/2',
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2Eh',
                    'dim': 1,
                    'from': {'index': '1/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '1/2',
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2Eh',
                    'dim': 1,
                    'from': {'index': '3/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '3/2',
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2Eh',
                    'dim': 1,
                    'from': {'index': '5/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '5/2',
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2Eh',
                    'dim': 1,
                    'from': {'index': '7/2', 'irrep': 'Eh', 'kappa': 1},
                    'index': '7/2',
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                }
            ],
            'twoJ_max': 7,
            'twoJ_min': 1,
            'vector_count': 20
        },
        'from': 'double/2Cinfv#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(1,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(3,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(5,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(7,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(9,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(11,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(13,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(13,2), 'multiplicity': 1}
            ]
        ],
        'rule': 'D^(J,p) | 2C_infv(C_inf) = sum_{n=1/2..J} (1E_n + 2E_n)   [independent of p]',
        'twoJ_max': 13,
        'u': [
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(1,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(3,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(5,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(7,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(9,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(11,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': '1Eh', 'index': Rational(13,2), 'multiplicity': 1},
                {'corepresentation': '2Eh', 'index': Rational(13,2), 'multiplicity': 1}
            ]
        ]
    },
    'subgroup_classes': {
        'classes': 'magnetic/Cinfv-Cinf#/subgroup_classes',
        'continuous': [{'preimage': 'double/2Cinf#', 'sections': []}],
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
            {'preimage': 'magnetic-double/2C1v-C1#', 'sections': ['magnetic-double/C1v-C1#']},
            {'preimage': 'magnetic-double/2C2v-C2#', 'sections': []},
            {'preimage': 'magnetic-double/2C3v-C3#', 'sections': ['magnetic-double/C3v-C3#']},
            {'preimage': 'magnetic-double/2C4v-C4#', 'sections': []},
            {'preimage': 'magnetic-double/2C5v-C5#', 'sections': ['magnetic-double/C5v-C5#']},
            {'preimage': 'magnetic-double/2C6v-C6#', 'sections': []},
            {'preimage': 'magnetic-double/2C7v-C7#', 'sections': ['magnetic-double/C7v-C7#']},
            {'preimage': 'magnetic-double/2C8v-C8#', 'sections': []},
            {'preimage': 'magnetic-double/2C9v-C9#', 'sections': ['magnetic-double/C9v-C9#']},
            {'preimage': 'magnetic-double/2C10v-C10#', 'sections': []},
            {
                'preimage': 'magnetic-double/2C11v-C11#',
                'sections': ['magnetic-double/C11v-C11#']
            },
            {'preimage': 'magnetic-double/2C12v-C12#', 'sections': []}
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': '1Eh',
            'index': 'n',
            'symmetrized_cube': [{'corepresentation': '1Eh', 'index': '3n', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E', 'index': '2n', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2Eh',
            'index': 'n',
            'symmetrized_cube': [{'corepresentation': '2Eh', 'index': '3n', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E', 'index': '2n', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2Cinf#/character_functions/irrep_families',
    'vector_corepresentations': 'magnetic/Cinfv-Cinf#/corepresentations',
    'vector_products': 'magnetic/Cinfv-Cinf#/fusion',
    'vector_series': [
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
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1/2',
            'level': '1Eh',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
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
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '3/2',
            'level': '1Eh',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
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
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '5/2',
            'level': '1Eh',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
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
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '7/2',
            'level': '1Eh',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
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
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1/2',
            'level': '2Eh',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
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
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '3/2',
            'level': '2Eh',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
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
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '5/2',
            'level': '2Eh',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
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
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '7/2',
            'level': '2Eh',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 6, '1,2': 10, '1,3': 13, '2,1': 10, '2,2': 18, '3,1': 13},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 6, '1,2': 10, '1,3': 13, '2,1': 10, '2,2': 18, '3,1': 13},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 6, '1,3': 9, '2,1': 10, '2,2': 18, '3,1': 9},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 10, '1,3': 9, '2,1': 6, '2,2': 18, '3,1': 9},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [2, 1, 1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [2, 1]},
                'polar_even': {'denominator': [1, 2], 'numerator': [2, 1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [2, 1, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 16, '1,2': 29, '1,3': 41, '2,1': 29, '2,2': 54, '3,1': 41},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 16, '1,2': 29, '1,3': 41, '2,1': 29, '2,2': 54, '3,1': 41},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 12, '1,2': 21, '1,3': 33, '2,1': 29, '2,2': 54, '3,1': 33},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 12, '1,2': 29, '1,3': 33, '2,1': 21, '2,2': 54, '3,1': 33},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [4, 3, 5, 3, 1]},
                'axial_odd': {'denominator': [1, 2], 'numerator': [4, 3, 2, 1]},
                'polar_even': {'denominator': [1, 2], 'numerator': [4, 3, 2, 1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [4, 3, 5, 3, 1]}
            }
        }
    ]
}
