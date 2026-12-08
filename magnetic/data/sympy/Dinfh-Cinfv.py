# Dinfh-Cinfv (D_infh(C_infv)): data/json/Dinfh-Cinfv.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'class_space': 'rotation/Cinfv#/character_functions/class_space',
    'clebsch_gordan': {
        'corepresentations': ['A1', 'A2', 'E'],
        'group': 'D_infh(C_infv)',
        'kind': 'family-law',
        'products': [
            {
                'a': {'corepresentation': 'A1'},
                'b': {'corepresentation': 'A1'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'A1'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'A1'},
                'b': {'corepresentation': 'A2'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'A2'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'A1'},
                'b': {'corepresentation': 'E', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'E', 'index': 'n'},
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
                'b': {'corepresentation': 'A2'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'A1'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'A2'},
                'b': {'corepresentation': 'E', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'E', 'index': 'n'},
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
                'b': {'corepresentation': 'E', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'E', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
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
                'a': {'corepresentation': 'E', 'index': 'm'},
                'b': {'corepresentation': 'E', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': {'corepresentation': 'A1'},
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
                        'c': {'corepresentation': 'A2'},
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
                'a': {'corepresentation': 'E', 'index': 'm'},
                'b': {'corepresentation': 'E', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'E', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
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
            'e1, e2 and f1, f2: the bases of the two factors in the stored form (the rotation-diagonal basis of section 9, or the two irreps of a pair, section 37.2); |1>, |2>: the partners of the result, C = E/sqrt(N) (section 38)',
            'every block satisfies (D1(h) (x) D2(h)) C = C D(h) for h in H and (U1 (x) U2) C = C* U for the representative, U = N in case (a); its rows and coefficients are the same at every index pair of its condition',
            'the rule of section 38: in a square the exchange-symmetric copies first, then the antisymmetric ones; otherwise row order; at multiplicity 1 the first nonzero entry of column 1 has a positive real part or is i times a positive number (case a), or is positive (case c)',
            'A_1 (x) A_1: A_1 |1> = e1 f1',
            'A_1 (x) A_2: A_2 |1> = e1 f1',
            'A_1 (x) E_n: E_n |1> = e1 f1, |2> = e1 f2',
            'A_2 (x) A_2: A_1 |1> = e1 f1',
            'A_2 (x) E_n: E_n |1> = e1 f1, |2> = -e1 f2',
            'E_m (x) E_n, m > n: E_(m-n) |1> = e1 f2, |2> = e2 f1; E_(m+n) |1> = e1 f1, |2> = e2 f2',
            'E_m (x) E_n, m == n: A_1 |1> = (e1 f2 + e2 f1)/sqrt2; A_2 |1> = (e1 f2 - e2 f1)/sqrt2; E_2n |1> = e1 f1, |2> = e2 f2',
            'E_m (x) E_n, m < n: E_(n-m) |1> = e2 f1, |2> = e1 f2; E_(m+n) |1> = e1 f1, |2> = e2 f2'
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
                'sv': {'f': 'trig', 'terms': [], 'var': 'phi'}
            }
        ],
        'classes': [{'component': 'Cphi', 't0': [0, 1], 't1': [1, 2]}, {'component': 'sv'}],
        'rows': [['A1'], ['A2'], ['E']]
    },
    'corepresentations': [
        {
            'N': {'diag': ['1'], 'form': 'diagonal'},
            'case': 'a',
            'family': 'A1',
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
                        'component': 'iCphi',
                        'mass': [1, 2]
                    }
                ],
                'value': 1
            }
        },
        {
            'N': {'diag': ['1'], 'form': 'diagonal'},
            'case': 'a',
            'family': 'A2',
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
                        'component': 'iCphi',
                        'mass': [1, 2]
                    }
                ],
                'value': 1
            }
        },
        {
            'N': {'diag': ['1', '1'], 'form': 'diagonal'},
            'case': 'a',
            'family': 'E',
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
                                    'cos': Rational(2,1),
                                    'harmonic': {'coefficient': 2, 'constant': 0, 'index_symbol': 'n'},
                                    'sin': Rational(0,1)
                                }
                            ],
                            'var': 'phi'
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
    'frame': {
        'matrix': [
            [Rational(1,1), Rational(0,1), Rational(0,1)],
            [Rational(0,1), Rational(1,1), Rational(0,1)],
            [Rational(0,1), Rational(0,1), Rational(1,1)]
        ]
    },
    'fusion': {
        'condition_grammar': ['always', 'm == n', 'm != n', 'm > n', 'm < n'],
        'corepresentations': ['A1', 'A2', 'E'],
        'index_grammar': ['m', 'n', 'm+n', 'm-n', 'n-m', '|m-n|', '2n'],
        'index_symbols': {'a': 'm', 'b': 'n', 'square': 'n'},
        'kind': 'family-law',
        'rules': [
            {
                'a': {'corepresentation': 'A1'},
                'b': {'corepresentation': 'A1'},
                'condition': 'always',
                'terms': [{'corepresentation': 'A1', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A1'},
                'b': {'corepresentation': 'A2'},
                'condition': 'always',
                'terms': [{'corepresentation': 'A2', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A1'},
                'b': {'corepresentation': 'E', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': 'E', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A2'},
                'b': {'corepresentation': 'A2'},
                'condition': 'always',
                'terms': [{'corepresentation': 'A1', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A2'},
                'b': {'corepresentation': 'E', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': 'E', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'E', 'index': 'm'},
                'b': {'corepresentation': 'E', 'index': 'n'},
                'condition': 'm != n',
                'terms': [
                    {'corepresentation': 'E', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': 'E', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': 'E', 'index': 'm'},
                'b': {'corepresentation': 'E', 'index': 'n'},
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
        'G': 'rotation/Dinfh#',
        'H': 'rotation/Cinfv#',
        'abstract_type': 'rotation/Dinfh#/group/abstract_type',
        'allowed_properties': [
            {
                'irrep': 'A2u',
                'jahn': 'aV',
                'properties': ['the toroidal moment'],
                'spaces': ['polar-1']
            },
            {
                'irrep': 'A2u',
                'jahn': 'aeV2',
                'properties': ['the linear magnetoelectric effect'],
                'spaces': ['polar-1', 'axial-2']
            },
            {
                'irrep': 'A2u',
                'jahn': 'aV[V2]',
                'properties': ['the piezotoroidic effect', 'the imaginary part of second-harmonic generation'],
                'spaces': ['piezoelectric']
            },
            {
                'irrep': 'A2u',
                'jahn': 'a[V2]V',
                'properties': ['spontaneous gyrotropic birefringence'],
                'spaces': ['piezoelectric']
            },
            {
                'irrep': 'A2u',
                'jahn': 'aV3',
                'properties': ['the imaginary part of the second-order susceptibility'],
                'spaces': ['polar-1', 'axial-2', 'piezoelectric']
            },
            {
                'irrep': 'A2u',
                'jahn': 'aV{V2}',
                'properties': ['the imaginary part of optical rectification'],
                'spaces': ['polar-1', 'axial-2']
            }
        ],
        'antiunitary_character': 'A2u',
        'centralizer': {
            'normalizer_index': {'reason': 'continuous-group', 'value': None},
            'symbol': "C_2h1'"
        },
        'gap_smallgroup_id': 'rotation/Dinfh#/group/gap_smallgroup_id',
        'hermann_mauguin': "inf/m'm",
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
                'record': 'rotation/Cinfv#'
            }
        },
        'magnetic_type': 'III',
        'normalizer': {'index': 2, 'symbol': "D_infh1'"},
        'preimage': 'magnetic-double/2Dinfh-Cinfv#',
        'subgroup': 'rotation/Dinfh#/subduction_subgroups/continuous/2',
        'symbol': 'D_infh(C_infv)',
        'symmetry_number': 'rotation/Dinfh#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/Dinfh#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'corepresentation': 'A1',
                'dim': 1,
                'generator_degrees': [1],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            },
            {
                'case': 'a',
                'corepresentation': 'A2',
                'dim': 1,
                'generator_degrees': [2],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'corepresentation': 'E',
                'dim': 2,
                'generator_degrees': [2],
                'hilbert_series': {'denominator': [2], 'numerator': [1]},
                'index': 'n'
            }
        ],
        'every_rank': {
            'electric': '1 for J even',
            'electric-toroidal': '0',
            'magnetic': '0',
            'magnetic-toroidal': '1 for J odd'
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
            {'J': 1, 'kind': 'magnetic-toroidal', 'multiplicity': 1},
            {'J': 2, 'kind': 'magnetic-toroidal', 'multiplicity': 0},
            {'J': 3, 'kind': 'magnetic-toroidal', 'multiplicity': 1},
            {'J': 4, 'kind': 'magnetic-toroidal', 'multiplicity': 0},
            {'J': 0, 'kind': 'magnetic', 'multiplicity': 0},
            {'J': 1, 'kind': 'magnetic', 'multiplicity': 0},
            {'J': 2, 'kind': 'magnetic', 'multiplicity': 0},
            {'J': 3, 'kind': 'magnetic', 'multiplicity': 0},
            {'J': 4, 'kind': 'magnetic', 'multiplicity': 0}
        ],
        'rings': {
            'axial_even': 'rotation/Dinf#/invariants',
            'axial_odd': 'rotation/Dinfh#/invariants',
            'polar_even': 'rotation/Dinfh#/invariants',
            'polar_odd': 'rotation/Cinfv#/invariants'
        },
        'two_vectors': {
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
            'kinds': ['polar_even', 'axial_odd'],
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
                'rotation/Dinfh#/invariants/vector_pairs/1/polynomials/4',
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
                'kinds': ['polar_even', 'polar_odd'],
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
                'counts': 'rotation/Cinfv#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/Cinfv#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/Cinfv#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/Cinfv#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 3},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 5},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 7},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {'0,1,0;0,1,1': Rational(1,1), '1,0,0;1,0,1': Rational(1,1)},
                            {'0,0,1;0,2,0': Rational(1,1), '0,0,1;2,0,0': Rational(1,1)},
                            {'0,0,1;0,0,2': Rational(1,1)}
                        ]
                    },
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
                'family': 'A1',
                'kramers': False,
                'rules': {
                    'electric': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [{'condition': 'always', 'count': 0}],
                    'magnetic-toroidal': [{'condition': 'J even', 'count': 0}, {'condition': 'J odd', 'count': 1}]
                }
            },
            {
                'case': 'a',
                'family': 'A2',
                'kramers': False,
                'rules': {
                    'electric': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [{'condition': 'always', 'count': 0}],
                    'magnetic-toroidal': [{'condition': 'J even', 'count': 0}, {'condition': 'J odd', 'count': 1}]
                }
            },
            {
                'case': 'a',
                'family': 'E',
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
                        {'condition': 'J even', 'count': 1},
                        {'condition': 'J odd, J < 2n', 'count': 0},
                        {'condition': 'J odd, J >= 2n', 'count': 1}
                    ],
                    'magnetic': [
                        {'condition': 'J even, J < 2n', 'count': 0},
                        {'condition': 'J even, J >= 2n', 'count': 1},
                        {'condition': 'J odd', 'count': 1}
                    ],
                    'magnetic-toroidal': [
                        {'condition': 'J even', 'count': 0},
                        {'condition': 'J odd, J < 2n', 'count': 1},
                        {'condition': 'J odd, J >= 2n', 'count': 2}
                    ]
                }
            }
        ],
        'file': 'data/level_couplings/Dinfh-Cinfv.json.gz',
        'levels': [
            {
                'alias': 'Sigma^+',
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A1',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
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
                    'magnetic-toroidal': {'count': [0, 1, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 1]}
                }
            },
            {
                'alias': 'Sigma^-',
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A2',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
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
                    'magnetic-toroidal': {'count': [0, 1, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 1]}
                }
            },
            {
                'alias': 'Pi',
                'case': 'a',
                'dimension': 2,
                'index': '1',
                'kramers': True,
                'level': 'E',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'Eg', 'multiplicity': 1},
                        {'irrep': 'A1u', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [2], 'electric-toroidal': [0, 2], 'magnetic': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 2]},
                    'electric-toroidal': {'count': [1, 0, 1, 1, 1]},
                    'magnetic': {'count': [0, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 1, 0, 2, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1, 0, 1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [1, 0, 0, 1]},
                    'magnetic': {'denominator': [1], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 1, 0, 1]}
                }
            },
            {
                'alias': 'Delta',
                'case': 'a',
                'dimension': 2,
                'index': '2',
                'kramers': True,
                'level': 'E',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'index': '4', 'irrep': 'Eg', 'multiplicity': 1},
                        {'irrep': 'A1u', 'multiplicity': 1}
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
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [1, 0, 1, 0, 1]},
                    'magnetic': {'count': [0, 1, 0, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 1, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 1]}
                }
            },
            {
                'alias': 'Phi',
                'case': 'a',
                'dimension': 2,
                'index': '3',
                'kramers': True,
                'level': 'E',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'index': '6', 'irrep': 'Eg', 'multiplicity': 1},
                        {'irrep': 'A1u', 'multiplicity': 1}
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
                    'electric': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'index': '4',
                'kramers': True,
                'level': 'E',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'index': '8', 'irrep': 'Eg', 'multiplicity': 1},
                        {'irrep': 'A1u', 'multiplicity': 1}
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
                    'electric': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 2},
                        {'index': '1', 'irrep': 'Eg', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'Eg', 'multiplicity': 1},
                        {'irrep': 'A1u', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'Eu', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 1, 4, 1, 4]},
                    'electric-toroidal': {'count': [1, 1, 2, 2, 2]},
                    'magnetic': {'count': [0, 2, 2, 2, 2]},
                    'magnetic-toroidal': {'count': [0, 3, 1, 4, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [2, 1, 2]},
                    'electric-toroidal': {'denominator': [1], 'numerator': [1, 0, 1]},
                    'magnetic': {'denominator': [1], 'numerator': [0, 2]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 3, 1, 1]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 3},
                        {'index': '1', 'irrep': 'Eg', 'multiplicity': 2},
                        {'index': '2', 'irrep': 'Eg', 'multiplicity': 2},
                        {'index': '3', 'irrep': 'Eg', 'multiplicity': 1},
                        {'index': '4', 'irrep': 'Eg', 'multiplicity': 1},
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
                    'electric': {'count': [3, 2, 7, 4, 9]},
                    'electric-toroidal': {'count': [2, 2, 5, 5, 6]},
                    'magnetic': {'count': [0, 4, 4, 6, 6]},
                    'magnetic-toroidal': {'count': [0, 5, 3, 8, 4]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [3, 2, 4, 2, 2]},
                    'electric-toroidal': {'denominator': [1], 'numerator': [2, 0, 3, 0, 1]},
                    'magnetic': {'denominator': [1], 'numerator': [0, 4, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 5, 3, 3, 1, 1]}
                }
            }
        ],
        'symbols': {'index': 'n', 'rank': 'J'}
    },
    'level_operators': [
        {
            'corepresentation': 'E',
            'index': 'n',
            'terms': [
                {'irrep': 'A1g', 'multiplicity': 1},
                {'index': '2n', 'irrep': 'Eg', 'multiplicity': 1},
                {'irrep': 'A1u', 'multiplicity': 1}
            ]
        }
    ],
    'orbit_space': {
        'G': 'rotation/Dinfh#/orbit_space',
        'H': 'rotation/Cinfv#/orbit_space',
        'images': {
            'axial_even': 'rotation/Dinf#/orbit_space',
            'axial_odd': 'rotation/Dinfh#/orbit_space',
            'polar_even': 'rotation/Dinfh#/orbit_space',
            'polar_odd': 'rotation/Cinfv#/orbit_space'
        }
    },
    'representative': {'component': 'c2p', 'turn': [0, 1]},
    'schema': 'point-group-atlas/magnetic/group-continuous/1',
    'signs': [
        {'component': 'Cphi', 'sign': 1},
        {'component': 'c2p', 'sign': -1},
        {'component': 'iCphi', 'sign': -1},
        {'component': 'sv', 'sign': 1}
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
                    'corepresentation': 'A1'
                }
            ],
            'irrep': 'A1g',
            'terms': [{'corepresentation': 'A1', 'multiplicity': 1}]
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
                    'corepresentation': 'A2'
                }
            ],
            'irrep': 'A2g',
            'terms': [{'corepresentation': 'A2', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'cases': [
                        {
                            'N': Rational(1,1),
                            'condition': 'n even',
                            'partners': [
                                {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                            ]
                        },
                        {
                            'N': Rational(1,1),
                            'condition': 'n odd',
                            'partners': [
                                {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]},
                                {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]}
                            ]
                        }
                    ],
                    'copy': 1,
                    'corepresentation': 'E',
                    'index': 'n'
                }
            ],
            'index': 'n',
            'irrep': 'Eg',
            'terms': [{'corepresentation': 'E', 'index': 'n', 'multiplicity': 1}]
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
                    'corepresentation': 'A2'
                }
            ],
            'irrep': 'A1u',
            'terms': [{'corepresentation': 'A2', 'multiplicity': 1}]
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
                    'corepresentation': 'A1'
                }
            ],
            'irrep': 'A2u',
            'terms': [{'corepresentation': 'A1', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'cases': [
                        {
                            'N': Rational(1,1),
                            'condition': 'n even',
                            'partners': [
                                {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]},
                                {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]}
                            ]
                        },
                        {
                            'N': Rational(1,1),
                            'condition': 'n odd',
                            'partners': [
                                {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                            ]
                        }
                    ],
                    'copy': 1,
                    'corepresentation': 'E',
                    'index': 'n'
                }
            ],
            'index': 'n',
            'irrep': 'Eu',
            'terms': [{'corepresentation': 'E', 'index': 'n', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'J_max': 4,
            'J_min': 0,
            'block_count': 15,
            'blocks': [
                {
                    'J': 0,
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': 'A1',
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
                    'corepresentation': 'E',
                    'dim': 2,
                    'from': {'index': '1', 'irrep': 'Eu', 'kappa': 1},
                    'index': '1',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 1}], 'mu': 2}
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'corepresentation': 'E',
                    'dim': 2,
                    'from': {'index': '1', 'irrep': 'Eg', 'kappa': 1},
                    'index': '1',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'E',
                    'dim': 2,
                    'from': {'index': '2', 'irrep': 'Eg', 'kappa': 1},
                    'index': '2',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 2}
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'A1',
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
                    'corepresentation': 'E',
                    'dim': 2,
                    'from': {'index': '1', 'irrep': 'Eu', 'kappa': 1},
                    'index': '1',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 1}], 'mu': 2}
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'E',
                    'dim': 2,
                    'from': {'index': '2', 'irrep': 'Eu', 'kappa': 1},
                    'index': '2',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'E',
                    'dim': 2,
                    'from': {'index': '3', 'irrep': 'Eu', 'kappa': 1},
                    'index': '3',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 3}], 'mu': 2}
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': 'E',
                    'dim': 2,
                    'from': {'index': '1', 'irrep': 'Eg', 'kappa': 1},
                    'index': '1',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'E',
                    'dim': 2,
                    'from': {'index': '2', 'irrep': 'Eg', 'kappa': 1},
                    'index': '2',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 2}
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'E',
                    'dim': 2,
                    'from': {'index': '3', 'irrep': 'Eg', 'kappa': 1},
                    'index': '3',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'E',
                    'dim': 2,
                    'from': {'index': '4', 'irrep': 'Eg', 'kappa': 1},
                    'index': '4',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 2}
                    ]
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
            [{'corepresentation': 'A1', 'multiplicity': 1}],
            [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 1, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A1', 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 2, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 2, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 3, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A1', 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 2, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 3, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 4, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 2, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 3, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 4, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 5, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A1', 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 2, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 3, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 4, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 5, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 6, 'multiplicity': 1}
            ]
        ],
        'rule': 'D^(J,p) | D_infh(C_infv) = [A_1 if p(-1)^J = +1 else A_2] + sum_{n=1..J} E_n',
        'u': [
            [{'corepresentation': 'A2', 'multiplicity': 1}],
            [
                {'corepresentation': 'A1', 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 1, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 2, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A1', 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 2, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 3, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 2, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 3, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 4, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A1', 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 2, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 3, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 4, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 5, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 2, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 3, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 4, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 5, 'multiplicity': 1},
                {'corepresentation': 'E', 'index': 6, 'multiplicity': 1}
            ]
        ]
    },
    'subduction_o3': 'rotation/Cinfv#/subduction_o3',
    'subgroup_classes': {
        'classes': 'rotation/Dinfh#/subduction_subgroups',
        'continuous': [
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infv)',
                'record': 'rotation/Cinf#',
                'symbol': 'C_inf'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/Cinfh-Cinf#',
                'symbol': 'C_infh(C_inf)'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infv)',
                'record': 'rotation/Cinfv#',
                'symbol': 'C_infv'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/Dinf-Cinf#',
                'symbol': 'D_inf(C_inf)'
            }
        ],
        'edges': [
            {'lower': 'Cinf', 'upper': 'Cinfh-Cinf'},
            {'lower': 'Cinf', 'upper': 'Cinfv'},
            {'lower': 'Cinf', 'upper': 'Dinf-Cinf'},
            {'lower': 'Cinfh-Cinf', 'upper': 'Dinfh-Cinfv'},
            {'lower': 'Cinfv', 'upper': 'Dinfh-Cinfv'},
            {'lower': 'Dinf-Cinf', 'upper': 'Dinfh-Cinfv'}
        ],
        'finite': [
            {
                'centralizer': 'D_infh(C_infv)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infv)',
                'record': 'rotation/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'D_infh(C_infv)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infv)',
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infv)',
                'record': 'rotation/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infv)',
                'record': 'rotation/C4#',
                'symbol': 'C_4'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infv)',
                'record': 'rotation/C5#',
                'symbol': 'C_5'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infv)',
                'record': 'rotation/C6#',
                'symbol': 'C_6'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infv)',
                'record': 'rotation/C7#',
                'symbol': 'C_7'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infv)',
                'record': 'rotation/C8#',
                'symbol': 'C_8'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infv)',
                'record': 'rotation/C9#',
                'symbol': 'C_9'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infv)',
                'record': 'rotation/C10#',
                'symbol': 'C_10'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infv)',
                'record': 'rotation/C11#',
                'symbol': 'C_11'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(C_infv)',
                'record': 'rotation/C12#',
                'symbol': 'C_12'
            },
            {
                'centralizer': 'D_infh(C_infv)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/S2-C1#',
                'symbol': 'S_2(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/S4-C2#',
                'symbol': 'S_4(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/S6-C3#',
                'symbol': 'S_6(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/S8-C4#',
                'symbol': 'S_8(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/S10-C5#',
                'symbol': 'S_10(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/S12-C6#',
                'symbol': 'S_12(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/S14-C7#',
                'symbol': 'S_14(C_7)',
                'unitary': {'N': 7, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/S16-C8#',
                'symbol': 'S_16(C_8)',
                'unitary': {'N': 8, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/S18-C9#',
                'symbol': 'S_18(C_9)',
                'unitary': {'N': 9, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/S20-C10#',
                'symbol': 'S_20(C_10)',
                'unitary': {'N': 10, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/S22-C11#',
                'symbol': 'S_22(C_11)',
                'unitary': {'N': 11, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/S24-C12#',
                'symbol': 'S_24(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            },
            {
                'centralizer': 'D_infh(C_infv)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/C1h-C1#',
                'symbol': 'C_1h(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': 'D_infh(C_infv)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/C3h-C3#',
                'symbol': 'C_3h(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/C4h-C4#',
                'symbol': 'C_4h(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/C5h-C5#',
                'symbol': 'C_5h(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/C6h-C6#',
                'symbol': 'C_6h(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/C7h-C7#',
                'symbol': 'C_7h(C_7)',
                'unitary': {'N': 7, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/C8h-C8#',
                'symbol': 'C_8h(C_8)',
                'unitary': {'N': 8, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/C9h-C9#',
                'symbol': 'C_9h(C_9)',
                'unitary': {'N': 9, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/C10h-C10#',
                'symbol': 'C_10h(C_10)',
                'unitary': {'N': 10, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/C11h-C11#',
                'symbol': 'C_11h(C_11)',
                'unitary': {'N': 11, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(C_infv)',
                'record': 'magnetic/C12h-C12#',
                'symbol': 'C_12h(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            },
            {
                'centralizer': 'D_2h(C_2v)',
                'magnetic_type': 'I',
                'normalizer': 'D_2h(C_2v)',
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': 'D_2h(C_2v)',
                'magnetic_type': 'I',
                'normalizer': 'D_4h(C_4v)',
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_6h(C_6v)',
                'record': 'rotation/C3v#',
                'symbol': 'C_3v'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_8h(C_8v)',
                'record': 'rotation/C4v#',
                'symbol': 'C_4v'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_10h(C_10v)',
                'record': 'rotation/C5v#',
                'symbol': 'C_5v'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_12h(C_12v)',
                'record': 'rotation/C6v#',
                'symbol': 'C_6v'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_14h(C_14v)',
                'record': 'rotation/C7v#',
                'symbol': 'C_7v'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_16h(C_16v)',
                'record': 'rotation/C8v#',
                'symbol': 'C_8v'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_18h(C_18v)',
                'record': 'rotation/C9v#',
                'symbol': 'C_9v'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_20h(C_20v)',
                'record': 'rotation/C10v#',
                'symbol': 'C_10v'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_22h(C_22v)',
                'record': 'rotation/C11v#',
                'symbol': 'C_11v'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_24h(C_24v)',
                'record': 'rotation/C12v#',
                'symbol': 'C_12v'
            },
            {
                'centralizer': 'D_2h(C_2v)',
                'magnetic_type': 'III',
                'normalizer': 'D_2h(C_2v)',
                'record': 'magnetic/D1-C1#',
                'symbol': 'D_1(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': 'D_2h(C_2v)',
                'magnetic_type': 'III',
                'normalizer': 'D_4h(C_4v)',
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_6h(C_6v)',
                'record': 'magnetic/D3-C3#',
                'symbol': 'D_3(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_8h(C_8v)',
                'record': 'magnetic/D4-C4#',
                'symbol': 'D_4(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_10h(C_10v)',
                'record': 'magnetic/D5-C5#',
                'symbol': 'D_5(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_12h(C_12v)',
                'record': 'magnetic/D6-C6#',
                'symbol': 'D_6(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_14h(C_14v)',
                'record': 'magnetic/D7-C7#',
                'symbol': 'D_7(C_7)',
                'unitary': {'N': 7, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_16h(C_16v)',
                'record': 'magnetic/D8-C8#',
                'symbol': 'D_8(C_8)',
                'unitary': {'N': 8, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_18h(C_18v)',
                'record': 'magnetic/D9-C9#',
                'symbol': 'D_9(C_9)',
                'unitary': {'N': 9, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_20h(C_20v)',
                'record': 'magnetic/D10-C10#',
                'symbol': 'D_10(C_10)',
                'unitary': {'N': 10, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_22h(C_22v)',
                'record': 'magnetic/D11-C11#',
                'symbol': 'D_11(C_11)',
                'unitary': {'N': 11, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_24h(C_24v)',
                'record': 'magnetic/D12-C12#',
                'symbol': 'D_12(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            },
            {
                'centralizer': 'D_2h(C_2v)',
                'magnetic_type': 'III',
                'normalizer': 'D_2h(C_2v)',
                'record': 'magnetic/D1h-C1v#',
                'symbol': 'D_1h(C_1v)',
                'unitary': {'N': 1, 'family': 'Cnv'}
            },
            {
                'centralizer': 'D_2h(C_2v)',
                'magnetic_type': 'III',
                'normalizer': 'D_4h(C_4v)',
                'record': 'magnetic/D2h-C2v#',
                'symbol': 'D_2h(C_2v)',
                'unitary': {'N': 2, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_6h(C_6v)',
                'record': 'magnetic/D3h-C3v#',
                'symbol': 'D_3h(C_3v)',
                'unitary': {'N': 3, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_8h(C_8v)',
                'record': 'magnetic/D4h-C4v#',
                'symbol': 'D_4h(C_4v)',
                'unitary': {'N': 4, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_10h(C_10v)',
                'record': 'magnetic/D5h-C5v#',
                'symbol': 'D_5h(C_5v)',
                'unitary': {'N': 5, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_12h(C_12v)',
                'record': 'magnetic/D6h-C6v#',
                'symbol': 'D_6h(C_6v)',
                'unitary': {'N': 6, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_14h(C_14v)',
                'record': 'magnetic/D7h-C7v#',
                'symbol': 'D_7h(C_7v)',
                'unitary': {'N': 7, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_16h(C_16v)',
                'record': 'magnetic/D8h-C8v#',
                'symbol': 'D_8h(C_8v)',
                'unitary': {'N': 8, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_18h(C_18v)',
                'record': 'magnetic/D9h-C9v#',
                'symbol': 'D_9h(C_9v)',
                'unitary': {'N': 9, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_20h(C_20v)',
                'record': 'magnetic/D10h-C10v#',
                'symbol': 'D_10h(C_10v)',
                'unitary': {'N': 10, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_22h(C_22v)',
                'record': 'magnetic/D11h-C11v#',
                'symbol': 'D_11h(C_11v)',
                'unitary': {'N': 11, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_24h(C_24v)',
                'record': 'magnetic/D12h-C12v#',
                'symbol': 'D_12h(C_12v)',
                'unitary': {'N': 12, 'family': 'Cnv'}
            },
            {
                'centralizer': 'D_2h(C_2v)',
                'magnetic_type': 'III',
                'normalizer': 'D_2h(C_2v)',
                'record': 'magnetic/D1d-C1v#',
                'symbol': 'D_1d(C_1v)',
                'unitary': {'N': 1, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_4h(C_4v)',
                'record': 'magnetic/D2d-C2v#',
                'symbol': 'D_2d(C_2v)',
                'unitary': {'N': 2, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_6h(C_6v)',
                'record': 'magnetic/D3d-C3v#',
                'symbol': 'D_3d(C_3v)',
                'unitary': {'N': 3, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_8h(C_8v)',
                'record': 'magnetic/D4d-C4v#',
                'symbol': 'D_4d(C_4v)',
                'unitary': {'N': 4, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_10h(C_10v)',
                'record': 'magnetic/D5d-C5v#',
                'symbol': 'D_5d(C_5v)',
                'unitary': {'N': 5, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_12h(C_12v)',
                'record': 'magnetic/D6d-C6v#',
                'symbol': 'D_6d(C_6v)',
                'unitary': {'N': 6, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_14h(C_14v)',
                'record': 'magnetic/D7d-C7v#',
                'symbol': 'D_7d(C_7v)',
                'unitary': {'N': 7, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_16h(C_16v)',
                'record': 'magnetic/D8d-C8v#',
                'symbol': 'D_8d(C_8v)',
                'unitary': {'N': 8, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_18h(C_18v)',
                'record': 'magnetic/D9d-C9v#',
                'symbol': 'D_9d(C_9v)',
                'unitary': {'N': 9, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_20h(C_20v)',
                'record': 'magnetic/D10d-C10v#',
                'symbol': 'D_10d(C_10v)',
                'unitary': {'N': 10, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_22h(C_22v)',
                'record': 'magnetic/D11d-C11v#',
                'symbol': 'D_11d(C_11v)',
                'unitary': {'N': 11, 'family': 'Cnv'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_24h(C_24v)',
                'record': 'magnetic/D12d-C12v#',
                'symbol': 'D_12d(C_12v)',
                'unitary': {'N': 12, 'family': 'Cnv'}
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A1',
            'symmetrized_cube': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A2',
            'symmetrized_cube': [{'corepresentation': 'A2', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2', 'multiplicity': 1}],
            'corepresentation': 'E',
            'index': 'n',
            'symmetrized_cube': [
                {'corepresentation': 'E', 'index': 'n', 'multiplicity': 1},
                {'corepresentation': 'E', 'index': '3n', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1', 'multiplicity': 1},
                {'corepresentation': 'E', 'index': '2n', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/Cinfv#/character_functions/irrep_families',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A2',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 6, '2,1': 1, '2,2': 11, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 8, '2,1': 3, '2,2': 11, '3,1': 8},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 4, '2,1': 3, '2,2': 11, '3,1': 4},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 5, '2,2': 11, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1',
            'level': 'E',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1, 0, 1, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 3, '2,1': 1, '2,2': 7, '3,1': 3},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 3, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 7, '3,1': 4},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 7, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '2',
            'level': 'E',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 1, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 1]}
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
            'index': '3',
            'level': 'E',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 1, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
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
            'index': '4',
            'level': 'E',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 5, '1,2': 7, '1,3': 13, '2,1': 5, '2,2': 23, '3,1': 13},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 7, '1,3': 17, '2,1': 7, '2,2': 23, '3,1': 17},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 12, '1,3': 9, '2,1': 7, '2,2': 23, '3,1': 9},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 7, '2,1': 12, '2,2': 23, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [2, 1, 2, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [2, 2, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [2, 1, 2]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [2, 1, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 9, '1,2': 17, '1,3': 27, '2,1': 13, '2,2': 43, '3,1': 27},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 17, '1,3': 33, '2,1': 17, '2,2': 43, '3,1': 33},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 9, '1,2': 22, '1,3': 24, '2,1': 17, '2,2': 43, '3,1': 24},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 13, '1,3': 20, '2,1': 22, '2,2': 43, '3,1': 20},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [3, 2, 4, 3, 2, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [3, 4, 4, 2, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [3, 2, 4, 2, 2]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [3, 2, 2, 1, 1]}
            }
        }
    ]
}
