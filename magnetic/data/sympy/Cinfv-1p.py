# Cinfv-1p (C_infv1'): data/json/Cinfv-1p.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'class_space': 'rotation/Cinfv#/character_functions/class_space',
    'clebsch_gordan': {
        'corepresentations': ['A1', 'A2', 'E'],
        'group': "C_infv1'",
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
            'A_2 (x) E_n: E_n |1> = i e1 f1, |2> = -i e1 f2',
            'E_m (x) E_n, m > n: E_(m-n) |1> = e1 f2, |2> = e2 f1; E_(m+n) |1> = e1 f1, |2> = e2 f2',
            'E_m (x) E_n, m == n: A_1 |1> = (e1 f2 + e2 f1)/sqrt2; A_2 |1> = (i e1 f2 - i e2 f1)/sqrt2; E_2n |1> = e1 f1, |2> = e2 f2',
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
        {'N': {'diag': ['1'], 'form': 'diagonal'}, 'case': 'a', 'family': 'A1'},
        {'N': {'diag': ['1'], 'form': 'diagonal'}, 'case': 'a', 'family': 'A2'},
        {
            'N': {'antidiag': ['1', '1'], 'form': 'anti-diagonal'},
            'case': 'a',
            'family': 'E',
            'index': 'n'
        }
    ],
    'domain': 'continuous',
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
        'G': 'rotation/Cinfv#',
        'abstract_type': 'O(2) x Z_2',
        'alternative_names': [{'source': 'ChenGuLiuWen2013', 'symbol': 'C_infv x Z_2^T'}],
        'centralizer': {
            'normalizer_index': {'reason': 'continuous-group', 'value': None},
            'symbol': "C_2h1'"
        },
        'gap_smallgroup_id': 'rotation/Cinfv#/group/gap_smallgroup_id',
        'hermann_mauguin': "infm1'",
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
                'record': 'rotation/Cinfv#'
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
        'normalizer': {'index': 2, 'symbol': "D_infh1'"},
        'preimage': 'magnetic-double/2Cinfv-1p#',
        'symbol': "C_infv1'",
        'symmetry_number': 'rotation/Cinfv#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/Cinfv#/subduction_basis',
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
        'every_rank': {'electric': '1', 'electric-toroidal': '0'},
        'multipoles': [
            {'J': 0, 'kind': 'electric', 'multiplicity': 1},
            {'J': 1, 'kind': 'electric', 'multiplicity': 1},
            {'J': 2, 'kind': 'electric', 'multiplicity': 1},
            {'J': 3, 'kind': 'electric', 'multiplicity': 1},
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
            'polar_even': 'rotation/Cinfv#/invariants',
            'polar_odd': 'rotation/Dinfh#/invariants'
        },
        'two_vectors': {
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
            'kinds': ['polar_even', 'axial_odd'],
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
                'rotation/Cinfv#/invariants/vector_pairs/1/polynomials/4',
                {'a': 3, 'b': 1, 'basis': []}
            ]
        },
        'vector_pairs': [
            {
                'counts': 'rotation/Cinfv#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/Cinfv#/invariants/vector_pairs/0/polynomials'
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
                'kinds': ['polar_even', 'polar_odd'],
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
                    'rotation/Cinfv#/invariants/vector_pairs/0/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/Cinfv#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/Cinfv#/invariants/vector_pairs/1/polynomials'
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
                'kinds': ['polar_odd', 'axial_odd'],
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
                    'rotation/Cinfv#/invariants/vector_pairs/1/polynomials/4',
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
                'counts': 'rotation/Cinfv#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/Cinfv#/invariants/vector_pairs/2/polynomials'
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
                    'rotation/Cinfv#/invariants/vector_pairs/2/polynomials/4',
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
                    'electric': [{'condition': 'always', 'count': 1}],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [{'condition': 'always', 'count': 0}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            },
            {
                'case': 'a',
                'family': 'A2',
                'kramers': False,
                'rules': {
                    'electric': [{'condition': 'always', 'count': 1}],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [{'condition': 'always', 'count': 0}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            },
            {
                'case': 'a',
                'family': 'E',
                'from': '1',
                'index': 'n',
                'kramers': True,
                'rules': {
                    'electric': [{'condition': 'J < 2n', 'count': 1}, {'condition': 'J >= 2n', 'count': 2}],
                    'electric-toroidal': [{'condition': 'J < 2n', 'count': 0}, {'condition': 'J >= 2n', 'count': 1}],
                    'magnetic': [{'condition': 'always', 'count': 1}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            }
        ],
        'file': 'data/level_couplings/Cinfv-1p.json.gz',
        'levels': [
            {
                'alias': 'Sigma^+',
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A1',
                'operators': {'even': [{'corepresentation': 'A1', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'Sigma^-',
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A2',
                'operators': {'even': [{'corepresentation': 'A1', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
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
                    'even': [
                        {'corepresentation': 'A1', 'multiplicity': 1},
                        {'corepresentation': 'E', 'index': '2', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 2, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [2], 'electric-toroidal': [2], 'magnetic': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 2, 2, 2]},
                    'electric-toroidal': {'count': [0, 0, 1, 1, 1]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1, 0, 1]},
                    'electric-toroidal': {'denominator': [1], 'numerator': [0, 0, 1]},
                    'magnetic': {'denominator': [1], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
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
                    'even': [
                        {'corepresentation': 'A1', 'multiplicity': 1},
                        {'corepresentation': 'E', 'index': '4', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 4, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 1]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1], 'numerator': [0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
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
                    'even': [
                        {'corepresentation': 'A1', 'multiplicity': 1},
                        {'corepresentation': 'E', 'index': '6', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 6, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1], 'numerator': [0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'index': '4',
                'kramers': True,
                'level': 'E',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1', 'multiplicity': 1},
                        {'corepresentation': 'E', 'index': '8', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 8, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [0, 1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [1], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1', 'multiplicity': 2},
                        {'corepresentation': 'E', 'index': '1', 'multiplicity': 1},
                        {'corepresentation': 'E', 'index': '2', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 1},
                        {'corepresentation': 'E', 'index': '1', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 3, 4, 4, 4]},
                    'electric-toroidal': {'count': [0, 1, 2, 2, 2]},
                    'magnetic': {'count': [1, 2, 2, 2, 2]},
                    'magnetic-toroidal': {'count': [0, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [2, 1, 1]},
                    'electric-toroidal': {'denominator': [1], 'numerator': [0, 1, 1]},
                    'magnetic': {'denominator': [1], 'numerator': [1, 1]},
                    'magnetic-toroidal': {'denominator': [1], 'numerator': [0, 1]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1', 'multiplicity': 3},
                        {'corepresentation': 'E', 'index': '1', 'multiplicity': 2},
                        {'corepresentation': 'E', 'index': '2', 'multiplicity': 2},
                        {'corepresentation': 'E', 'index': '3', 'multiplicity': 1},
                        {'corepresentation': 'E', 'index': '4', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 2},
                        {'corepresentation': 'E', 'index': '1', 'multiplicity': 2},
                        {'corepresentation': 'E', 'index': '2', 'multiplicity': 1},
                        {'corepresentation': 'E', 'index': '3', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 6,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [3, 5, 7, 8, 9]},
                    'electric-toroidal': {'count': [0, 2, 4, 5, 6]},
                    'magnetic': {'count': [2, 4, 5, 6, 6]},
                    'magnetic-toroidal': {'count': [0, 2, 3, 4, 4]}
                },
                'series': {
                    'electric': {'denominator': [1], 'numerator': [3, 2, 2, 1, 1]},
                    'electric-toroidal': {'denominator': [1], 'numerator': [0, 2, 2, 1, 1]},
                    'magnetic': {'denominator': [1], 'numerator': [2, 2, 1, 1]},
                    'magnetic-toroidal': {'denominator': [1], 'numerator': [0, 2, 1, 1]}
                }
            }
        ],
        'symbols': {'index': 'n', 'rank': 'J'}
    },
    'schema': 'point-group-atlas/magnetic/group-continuous/1',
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
        'rule': "D^(J,p) | C_infv1' = [A_1 if p(-1)^J = +1 else A_2] + sum_{n=1..J} E_n",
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
        'classes': 'rotation/Cinfv#/subduction_subgroups',
        'continuous': [
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'rotation/Cinf#',
                'symbol': 'C_inf'
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Cinf-1p#',
                'symbol': "C_inf1'"
            },
            {
                'centralizer': "C_21'",
                'class_size': 1,
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'rotation/Cinfv#',
                'symbol': 'C_infv'
            },
            {
                'centralizer': "C_21'",
                'class_size': 1,
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Cinfv-Cinf#',
                'symbol': 'C_infv(C_inf)'
            }
        ],
        'edges': [
            {'lower': 'Cinf', 'upper': 'Cinf-1p'},
            {'lower': 'Cinf', 'upper': 'Cinfv'},
            {'lower': 'Cinf', 'upper': 'Cinfv-Cinf'},
            {'lower': 'Cinf-1p', 'upper': 'Cinfv-1p'},
            {'lower': 'Cinfv', 'upper': 'Cinfv-1p'},
            {'lower': 'Cinfv-Cinf', 'upper': 'Cinfv-1p'}
        ],
        'finite': [
            {
                'centralizer': "C_infv1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 1,
                'record': 'rotation/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': "C_infv1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 2,
                'record': 'magnetic/C1-1p#',
                'symbol': "C_11'"
            },
            {
                'centralizer': "C_infv1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 2,
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': "C_infv1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 4,
                'record': 'magnetic/C2-1p#',
                'symbol': "C_21'"
            },
            {
                'centralizer': "C_infv1'",
                'class_size': 1,
                'group': {'N': 2, 'family': 'Cn'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 2,
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 3, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 3,
                'record': 'rotation/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 3, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 6,
                'record': 'magnetic/C3-1p#',
                'symbol': "C_31'"
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 4, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 4,
                'record': 'rotation/C4#',
                'symbol': 'C_4'
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 4, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 8,
                'record': 'magnetic/C4-1p#',
                'symbol': "C_41'"
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 4, 'family': 'Cn'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 4,
                'record': 'magnetic/C4-C2#',
                'symbol': 'C_4(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 5, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 5,
                'record': 'rotation/C5#',
                'symbol': 'C_5'
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 5, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 10,
                'record': 'magnetic/C5-1p#',
                'symbol': "C_51'"
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 6, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 6,
                'record': 'rotation/C6#',
                'symbol': 'C_6'
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 6, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 12,
                'record': 'magnetic/C6-1p#',
                'symbol': "C_61'"
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 6, 'family': 'Cn'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 6,
                'record': 'magnetic/C6-C3#',
                'symbol': 'C_6(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 7, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 7,
                'record': 'rotation/C7#',
                'symbol': 'C_7'
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 7, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 14,
                'record': 'magnetic/C7-1p#',
                'symbol': "C_71'"
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 8, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 8,
                'record': 'rotation/C8#',
                'symbol': 'C_8'
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 8, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 16,
                'record': 'magnetic/C8-1p#',
                'symbol': "C_81'"
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 8, 'family': 'Cn'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 8,
                'record': 'magnetic/C8-C4#',
                'symbol': 'C_8(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 9, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 9,
                'record': 'rotation/C9#',
                'symbol': 'C_9'
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 9, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 18,
                'record': 'magnetic/C9-1p#',
                'symbol': "C_91'"
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 10, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 10,
                'record': 'rotation/C10#',
                'symbol': 'C_10'
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 10, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 20,
                'record': 'magnetic/C10-1p#',
                'symbol': "C_101'"
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 10, 'family': 'Cn'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 10,
                'record': 'magnetic/C10-C5#',
                'symbol': 'C_10(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 11, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 11,
                'record': 'rotation/C11#',
                'symbol': 'C_11'
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 11, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 22,
                'record': 'magnetic/C11-1p#',
                'symbol': "C_111'"
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 12, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 12,
                'record': 'rotation/C12#',
                'symbol': 'C_12'
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 12, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 24,
                'record': 'magnetic/C12-1p#',
                'symbol': "C_121'"
            },
            {
                'centralizer': "C_inf1'",
                'class_size': 1,
                'group': {'N': 12, 'family': 'Cn'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "C_infv1'",
                'order': 12,
                'record': 'magnetic/C12-C6#',
                'symbol': 'C_12(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2v1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "C_2v1'",
                'order': 2,
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': "C_2v1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "C_2v1'",
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': "C_2v1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "C_2v1'",
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2v1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "C_4v1'",
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': "C_2v1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "C_4v1'",
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            },
            {
                'centralizer': "C_2v1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "C_4v1'",
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2v1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "C_2v1'",
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'N': 1, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "C_6v1'",
                'order': 6,
                'record': 'rotation/C3v#',
                'symbol': 'C_3v'
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "C_6v1'",
                'order': 12,
                'record': 'magnetic/C3v-1p#',
                'symbol': "C_3v1'"
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "C_6v1'",
                'order': 6,
                'record': 'magnetic/C3v-C3#',
                'symbol': 'C_3v(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "C_8v1'",
                'order': 8,
                'record': 'rotation/C4v#',
                'symbol': 'C_4v'
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "C_8v1'",
                'order': 16,
                'record': 'magnetic/C4v-1p#',
                'symbol': "C_4v1'"
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "C_8v1'",
                'order': 8,
                'record': 'magnetic/C4v-C4#',
                'symbol': 'C_4v(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "C_4v1'",
                'order': 8,
                'record': 'magnetic/C4v-C2v#',
                'symbol': 'C_4v(C_2v)',
                'unitary': {'N': 2, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "C_10v1'",
                'order': 10,
                'record': 'rotation/C5v#',
                'symbol': 'C_5v'
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "C_10v1'",
                'order': 20,
                'record': 'magnetic/C5v-1p#',
                'symbol': "C_5v1'"
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "C_10v1'",
                'order': 10,
                'record': 'magnetic/C5v-C5#',
                'symbol': 'C_5v(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "C_12v1'",
                'order': 12,
                'record': 'rotation/C6v#',
                'symbol': 'C_6v'
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "C_12v1'",
                'order': 24,
                'record': 'magnetic/C6v-1p#',
                'symbol': "C_6v1'"
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "C_12v1'",
                'order': 12,
                'record': 'magnetic/C6v-C6#',
                'symbol': 'C_6v(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "C_6v1'",
                'order': 12,
                'record': 'magnetic/C6v-C3v#',
                'symbol': 'C_6v(C_3v)',
                'unitary': {'N': 3, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "C_14v1'",
                'order': 14,
                'record': 'rotation/C7v#',
                'symbol': 'C_7v'
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "C_14v1'",
                'order': 28,
                'record': 'magnetic/C7v-1p#',
                'symbol': "C_7v1'"
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "C_14v1'",
                'order': 14,
                'record': 'magnetic/C7v-C7#',
                'symbol': 'C_7v(C_7)',
                'unitary': {'N': 7, 'family': 'Cn'}
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "C_16v1'",
                'order': 16,
                'record': 'rotation/C8v#',
                'symbol': 'C_8v'
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "C_16v1'",
                'order': 32,
                'record': 'magnetic/C8v-1p#',
                'symbol': "C_8v1'"
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "C_16v1'",
                'order': 16,
                'record': 'magnetic/C8v-C8#',
                'symbol': 'C_8v(C_8)',
                'unitary': {'N': 8, 'family': 'Cn'}
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "C_8v1'",
                'order': 16,
                'record': 'magnetic/C8v-C4v#',
                'symbol': 'C_8v(C_4v)',
                'unitary': {'N': 4, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "C_18v1'",
                'order': 18,
                'record': 'rotation/C9v#',
                'symbol': 'C_9v'
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "C_18v1'",
                'order': 36,
                'record': 'magnetic/C9v-1p#',
                'symbol': "C_9v1'"
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "C_18v1'",
                'order': 18,
                'record': 'magnetic/C9v-C9#',
                'symbol': 'C_9v(C_9)',
                'unitary': {'N': 9, 'family': 'Cn'}
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "C_20v1'",
                'order': 20,
                'record': 'rotation/C10v#',
                'symbol': 'C_10v'
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "C_20v1'",
                'order': 40,
                'record': 'magnetic/C10v-1p#',
                'symbol': "C_10v1'"
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "C_20v1'",
                'order': 20,
                'record': 'magnetic/C10v-C10#',
                'symbol': 'C_10v(C_10)',
                'unitary': {'N': 10, 'family': 'Cn'}
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "C_10v1'",
                'order': 20,
                'record': 'magnetic/C10v-C5v#',
                'symbol': 'C_10v(C_5v)',
                'unitary': {'N': 5, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "C_22v1'",
                'order': 22,
                'record': 'rotation/C11v#',
                'symbol': 'C_11v'
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "C_22v1'",
                'order': 44,
                'record': 'magnetic/C11v-1p#',
                'symbol': "C_11v1'"
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "C_22v1'",
                'order': 22,
                'record': 'magnetic/C11v-C11#',
                'symbol': 'C_11v(C_11)',
                'unitary': {'N': 11, 'family': 'Cn'}
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "C_24v1'",
                'order': 24,
                'record': 'rotation/C12v#',
                'symbol': 'C_12v'
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "C_24v1'",
                'order': 48,
                'record': 'magnetic/C12v-1p#',
                'symbol': "C_12v1'"
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "C_24v1'",
                'order': 24,
                'record': 'magnetic/C12v-C12#',
                'symbol': 'C_12v(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            },
            {
                'centralizer': "C_21'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "C_12v1'",
                'order': 24,
                'record': 'magnetic/C12v-C6v#',
                'symbol': 'C_12v(C_6v)',
                'unitary': {'N': 6, 'family': 'Cnv'}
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
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A2',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 5, '2,2': 11, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 8, '2,1': 3, '2,2': 11, '3,1': 8},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 6, '2,1': 3, '2,2': 11, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 5, '1,3': 2, '2,1': 1, '2,2': 11, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1',
            'level': 'E',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1, 0, 1, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 1]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 7, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 3, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 3, '2,1': 3, '2,2': 7, '3,1': 3},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 7, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '2',
            'level': 'E',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 1, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 1]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 1]}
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
            'index': '3',
            'level': 'E',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 1, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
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
            'index': '4',
            'level': 'E',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 4, '1,2': 7, '1,3': 9, '2,1': 12, '2,2': 23, '3,1': 9},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 7, '1,3': 17, '2,1': 7, '2,2': 23, '3,1': 17},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 5, '1,3': 13, '2,1': 7, '2,2': 23, '3,1': 13},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 7, '2,1': 5, '2,2': 23, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [2, 1, 2, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [2, 2, 2]},
                'polar_even': {'denominator': [1, 2], 'numerator': [2, 1, 1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [2, 1, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 9, '1,2': 17, '1,3': 24, '2,1': 22, '2,2': 43, '3,1': 24},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 17, '1,3': 33, '2,1': 17, '2,2': 43, '3,1': 33},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 9, '1,2': 13, '1,3': 27, '2,1': 17, '2,2': 43, '3,1': 27},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 22, '1,3': 20, '2,1': 13, '2,2': 43, '3,1': 20},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [2, 2], 'numerator': [3, 2, 4, 3, 2, 1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [3, 4, 4, 2, 2]},
                'polar_even': {'denominator': [1, 2], 'numerator': [3, 2, 2, 1, 1]},
                'polar_odd': {'denominator': [2, 2], 'numerator': [3, 2, 4, 2, 2]}
            }
        }
    ]
}
