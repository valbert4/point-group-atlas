# Cinfh-Cinf (C_infh(C_inf)): data/json/Cinfh-Cinf.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'class_space': 'rotation/Cinf#/character_functions/class_space',
    'clebsch_gordan': {
        'corepresentations': ['A', '1E'],
        'group': 'C_infh(C_inf)',
        'kind': 'family-law',
        'products': [
            {
                'a': {'corepresentation': 'A'},
                'b': {'corepresentation': 'A'},
                'condition': 'always',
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
                'a': {'corepresentation': 'A'},
                'b': {'corepresentation': '1E', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1E', 'index': 'n'},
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
                'b': {'corepresentation': '1E', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1E', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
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
                'a': {'corepresentation': '1E', 'index': 'm'},
                'b': {'corepresentation': '1E', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': {'corepresentation': 'A'},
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
                        'c': {'corepresentation': 'A'},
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
                'a': {'corepresentation': '1E', 'index': 'm'},
                'b': {'corepresentation': '1E', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1E', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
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
            'e1, e2 and f1, f2: the bases of the two factors in the stored form (the rotation-diagonal basis of section 9, or the two irreps of a pair, section 37.2); |1>, |2>: the partners of the result, C = E/sqrt(N) (section 38)',
            'every block satisfies (D1(h) (x) D2(h)) C = C D(h) for h in H and (U1 (x) U2) C = C* U for the representative, U = N in case (a) and ((0, 1), (1, 0)) on the two irreps of a pair in case (c); its rows and coefficients are the same at every index pair of its condition',
            'the rule of section 38: in a square the exchange-symmetric copies first, then the antisymmetric ones; otherwise row order; at multiplicity 1 the first nonzero entry of column 1 has a positive real part or is i times a positive number (case a), or is positive (case c)',
            'A (x) A: A |1> = e1 f1',
            'A (x) 1E_n 2E_n: 1E_n 2E_n |1> = e1 f1, |2> = e1 f2',
            '1E_m 2E_m (x) 1E_n 2E_n, m > n: 1E_(m-n) 2E_(m-n) |1> = e1 f2, |2> = e2 f1; 1E_(m+n) 2E_(m+n) |1> = e1 f1, |2> = e2 f2',
            '1E_m 2E_m (x) 1E_n 2E_n, m == n: A (kappa 1, exchange-symmetric) |1> = (e1 f2 + e2 f1)/sqrt2; A (kappa 2, exchange-antisymmetric) |1> = (i e1 f2 - i e2 f1)/sqrt2; 1E_2n 2E_2n |1> = e1 f1, |2> = e2 f2',
            '1E_m 2E_m (x) 1E_n 2E_n, m < n: 1E_(n-m) 2E_(n-m) |1> = e2 f1, |2> = e1 f2; 1E_(m+n) 2E_(m+n) |1> = e1 f1, |2> = e2 f2'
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
                }
            }
        ],
        'classes': [{'component': 'Cphi', 't0': [0, 1], 't1': [1, 2]}],
        'rows': [['A'], ['1E', '2E']]
    },
    'corepresentations': [
        {
            'N': {'diag': ['1'], 'form': 'diagonal'},
            'case': 'a',
            'family': 'A',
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
                        'component': 'iCphi',
                        'mass': [1, 1]
                    }
                ],
                'value': 1
            }
        },
        {
            'case': 'c',
            'family': '1E',
            'index': 'n',
            'indicator': {
                'integral': [
                    {
                        'chi': {
                            'f': 'trig',
                            'terms': [
                                {
                                    'cos': Rational(1,1),
                                    'harmonic': {'coefficient': 2, 'constant': 0, 'index_symbol': 'n'},
                                    'sin': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                                }
                            ],
                            'var': 'phi'
                        },
                        'component': 'iCphi',
                        'mass': [1, 1]
                    }
                ],
                'value': 0
            },
            'partner': '2E'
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
        'corepresentations': ['A', '1E'],
        'index_grammar': ['m', 'n', 'm+n', 'm-n', 'n-m', '|m-n|', '2n'],
        'index_symbols': {'a': 'm', 'b': 'n', 'square': 'n'},
        'kind': 'family-law',
        'rules': [
            {
                'a': {'corepresentation': 'A'},
                'b': {'corepresentation': 'A'},
                'condition': 'always',
                'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'A'},
                'b': {'corepresentation': '1E', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1E', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1E', 'index': 'm'},
                'b': {'corepresentation': '1E', 'index': 'n'},
                'condition': 'm != n',
                'terms': [
                    {'corepresentation': '1E', 'index': '|m-n|', 'multiplicity': 1},
                    {'corepresentation': '1E', 'index': 'm+n', 'multiplicity': 1}
                ]
            },
            {
                'a': {'corepresentation': '1E', 'index': 'm'},
                'b': {'corepresentation': '1E', 'index': 'n'},
                'condition': 'm == n',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E', 'index': '2n', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/Cinfh#',
        'H': 'rotation/Cinf#',
        'abstract_type': 'rotation/Cinfh#/group/abstract_type',
        'allowed_properties': [
            {
                'irrep': 'Au',
                'jahn': 'aV',
                'properties': ['the toroidal moment'],
                'spaces': ['polar-1']
            },
            {
                'irrep': 'Au',
                'jahn': 'aeV2',
                'properties': ['the linear magnetoelectric effect'],
                'spaces': ['polar-1', 'axial-2']
            },
            {
                'irrep': 'Au',
                'jahn': 'aV[V2]',
                'properties': ['the piezotoroidic effect', 'the imaginary part of second-harmonic generation'],
                'spaces': ['piezoelectric']
            },
            {
                'irrep': 'Au',
                'jahn': 'a[V2]V',
                'properties': ['spontaneous gyrotropic birefringence'],
                'spaces': ['piezoelectric']
            },
            {
                'irrep': 'Au',
                'jahn': 'aV3',
                'properties': ['the imaginary part of the second-order susceptibility'],
                'spaces': ['polar-1', 'axial-2', 'piezoelectric']
            },
            {
                'irrep': 'Au',
                'jahn': 'aV{V2}',
                'properties': ['the imaginary part of optical rectification'],
                'spaces': ['polar-1', 'axial-2']
            }
        ],
        'antiunitary_character': 'Au',
        'centralizer': {'normalizer_index': 2, 'symbol': "C_infh1'"},
        'gap_smallgroup_id': 'rotation/Cinfh#/group/gap_smallgroup_id',
        'hermann_mauguin': "inf/m'",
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
                'record': 'rotation/Cinf#'
            }
        },
        'magnetic_type': 'III',
        'normalizer': {'index': 4, 'symbol': "D_infh1'"},
        'preimage': 'magnetic-double/2Cinfh-Cinf#',
        'subgroup': 'rotation/Cinfh#/subduction_subgroups/continuous/0',
        'symbol': 'C_infh(C_inf)',
        'symmetry_number': 'rotation/Cinfh#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/Cinfh#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'corepresentation': 'A',
                'dim': 1,
                'generator_degrees': [1],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            },
            {
                'case': 'c',
                'corepresentation': '1E',
                'dim': 2,
                'generator_degrees': [2],
                'hilbert_series': {'denominator': [2], 'numerator': [1]},
                'index': 'n'
            }
        ],
        'every_rank': {
            'electric': '1 for J even',
            'electric-toroidal': '1 for J odd',
            'magnetic': '1 for J even',
            'magnetic-toroidal': '1 for J odd'
        },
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
            {'J': 4, 'kind': 'electric-toroidal', 'multiplicity': 0},
            {'J': 0, 'kind': 'magnetic-toroidal', 'multiplicity': 0},
            {'J': 1, 'kind': 'magnetic-toroidal', 'multiplicity': 1},
            {'J': 2, 'kind': 'magnetic-toroidal', 'multiplicity': 0},
            {'J': 3, 'kind': 'magnetic-toroidal', 'multiplicity': 1},
            {'J': 4, 'kind': 'magnetic-toroidal', 'multiplicity': 0},
            {'J': 0, 'kind': 'magnetic', 'multiplicity': 1},
            {'J': 1, 'kind': 'magnetic', 'multiplicity': 0},
            {'J': 2, 'kind': 'magnetic', 'multiplicity': 1},
            {'J': 3, 'kind': 'magnetic', 'multiplicity': 0},
            {'J': 4, 'kind': 'magnetic', 'multiplicity': 1}
        ],
        'rings': {
            'axial_even': 'rotation/Cinf#/invariants',
            'axial_odd': 'rotation/Cinfh#/invariants',
            'polar_even': 'rotation/Cinfh#/invariants',
            'polar_odd': 'rotation/Cinf#/invariants'
        },
        'two_vectors': {
            'counts': 'rotation/Cinfh#/invariants/vector_pairs/0/counts',
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': 'rotation/Cinfh#/invariants/vector_pairs/0/polynomials'
        },
        'vector_pairs': [
            {
                'counts': 'rotation/Cinfh#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/Cinfh#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/Cinfh#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': 'rotation/Cinfh#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/Cinfh#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/Cinfh#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/Cinfh#/invariants/vector_pairs/2/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/Cinfh#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': 'rotation/Cinfh#/invariants/vector_pairs/2/counts',
                'kinds': ['polar_odd', 'axial_even'],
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
                'kinds': ['polar_odd', 'axial_odd'],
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
                'family': 'A',
                'kramers': False,
                'rules': {
                    'electric': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'electric-toroidal': [{'condition': 'J even', 'count': 0}, {'condition': 'J odd', 'count': 1}],
                    'magnetic': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'magnetic-toroidal': [{'condition': 'J even', 'count': 0}, {'condition': 'J odd', 'count': 1}]
                }
            },
            {
                'case': 'c',
                'family': '1E',
                'from': '1',
                'index': 'n',
                'kramers': True,
                'rules': {
                    'electric': [
                        {'condition': 'J even, J < 2n', 'count': 1},
                        {'condition': 'J even, J >= 2n', 'count': 3},
                        {'condition': 'J odd', 'count': 1}
                    ],
                    'electric-toroidal': [
                        {'condition': 'J even', 'count': 1},
                        {'condition': 'J odd, J < 2n', 'count': 1},
                        {'condition': 'J odd, J >= 2n', 'count': 3}
                    ],
                    'magnetic': [
                        {'condition': 'J even, J < 2n', 'count': 1},
                        {'condition': 'J even, J >= 2n', 'count': 3},
                        {'condition': 'J odd', 'count': 1}
                    ],
                    'magnetic-toroidal': [
                        {'condition': 'J even', 'count': 1},
                        {'condition': 'J odd, J < 2n', 'count': 1},
                        {'condition': 'J odd, J >= 2n', 'count': 3}
                    ]
                }
            }
        ],
        'file': 'data/level_couplings/Cinfh-Cinf.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A',
                'operators': {'terms': [{'irrep': 'Ag', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [1, 0, 1, 0, 1]},
                    'magnetic-toroidal': {'count': [0, 1, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [0, 1]},
                    'magnetic': {'denominator': [2], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [0, 1]}
                }
            },
            {
                'blocks': ['1E', '2E'],
                'case': 'c',
                'dimension': 2,
                'index': '1',
                'kramers': True,
                'level': '1E',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'index': '2', 'irrep': '1Eg', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {
                        'electric': [1, 2],
                        'electric-toroidal': [0, 2],
                        'magnetic': [1, 2],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 3, 1, 3]},
                    'electric-toroidal': {'count': [1, 1, 1, 3, 1]},
                    'magnetic': {'count': [1, 1, 3, 1, 3]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 3, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1, 1, 2]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [1, 1, 0, 2]},
                    'magnetic': {'denominator': [2], 'numerator': [1, 1, 2]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1, 1, 0, 2]}
                }
            },
            {
                'blocks': ['1E', '2E'],
                'case': 'c',
                'dimension': 2,
                'index': '2',
                'kramers': True,
                'level': '1E',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'index': '4', 'irrep': '1Eg', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [0, 2],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 3]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [1, 1, 1, 1, 3]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1, 1, 0, 0, 2]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [1, 1, 0, 0, 0, 2]},
                    'magnetic': {'denominator': [2], 'numerator': [1, 1, 0, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1, 1, 0, 0, 0, 2]}
                }
            },
            {
                'blocks': ['1E', '2E'],
                'case': 'c',
                'dimension': 2,
                'index': '3',
                'kramers': True,
                'level': '1E',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'index': '6', 'irrep': '1Eg', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [0, 2],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1, 1, 0, 0, 0, 0, 2]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 2]},
                    'magnetic': {'denominator': [2], 'numerator': [1, 1, 0, 0, 0, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'blocks': ['1E', '2E'],
                'case': 'c',
                'dimension': 2,
                'index': '4',
                'kramers': True,
                'level': '1E',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'index': '8', 'irrep': '1Eg', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [0, 2],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [1, 1, 1, 1, 1]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [1, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 2]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 2]},
                    'magnetic': {'denominator': [2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 2},
                        {'index': '1', 'irrep': '1Eg', 'multiplicity': 1},
                        {'index': '2', 'irrep': '1Eg', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 1},
                        {'index': '1', 'irrep': '1Eu', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 3, 6, 3, 6]},
                    'electric-toroidal': {'count': [1, 4, 3, 6, 3]},
                    'magnetic': {'count': [2, 3, 6, 3, 6]},
                    'magnetic-toroidal': {'count': [1, 4, 3, 6, 3]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [2, 3, 4]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [1, 4, 2, 2]},
                    'magnetic': {'denominator': [2], 'numerator': [2, 3, 4]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [1, 4, 2, 2]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 3},
                        {'index': '1', 'irrep': '1Eg', 'multiplicity': 2},
                        {'index': '2', 'irrep': '1Eg', 'multiplicity': 2},
                        {'index': '3', 'irrep': '1Eg', 'multiplicity': 1},
                        {'index': '4', 'irrep': '1Eg', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 2},
                        {'index': '1', 'irrep': '1Eu', 'multiplicity': 2},
                        {'index': '2', 'irrep': '1Eu', 'multiplicity': 1},
                        {'index': '3', 'irrep': '1Eu', 'multiplicity': 1}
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
                    'electric': {'count': [3, 6, 11, 10, 15]},
                    'electric-toroidal': {'count': [2, 7, 8, 13, 10]},
                    'magnetic': {'count': [3, 6, 11, 10, 15]},
                    'magnetic-toroidal': {'count': [2, 7, 8, 13, 10]}
                },
                'series': {
                    'electric': {'denominator': [2], 'numerator': [3, 6, 8, 4, 4]},
                    'electric-toroidal': {'denominator': [2], 'numerator': [2, 7, 6, 6, 2, 2]},
                    'magnetic': {'denominator': [2], 'numerator': [3, 6, 8, 4, 4]},
                    'magnetic-toroidal': {'denominator': [2], 'numerator': [2, 7, 6, 6, 2, 2]}
                }
            }
        ],
        'symbols': {'index': 'n', 'rank': 'J'}
    },
    'level_operators': [
        {
            'corepresentation': '1E',
            'index': 'n',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'index': '2n', 'irrep': '1Eg', 'multiplicity': 1},
                {'irrep': 'Au', 'multiplicity': 1}
            ]
        }
    ],
    'orbit_space': {
        'G': 'rotation/Cinfh#/orbit_space',
        'H': 'rotation/Cinf#/orbit_space',
        'images': {
            'axial_even': 'rotation/Cinf#/orbit_space',
            'axial_odd': 'rotation/Cinfh#/orbit_space',
            'polar_even': 'rotation/Cinfh#/orbit_space',
            'polar_odd': 'rotation/Cinf#/orbit_space'
        }
    },
    'representative': {'component': 'iCphi', 'turn': [0, 1]},
    'schema': 'point-group-atlas/magnetic/group-continuous/1',
    'signs': [{'component': 'Cphi', 'sign': 1}, {'component': 'iCphi', 'sign': -1}],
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
                    'corepresentation': 'A'
                }
            ],
            'irrep': 'Ag',
            'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'cases': [
                        {
                            'N': Rational(1,1),
                            'condition': 'always',
                            'partners': [
                                {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                            ]
                        }
                    ],
                    'copy': 1,
                    'corepresentation': '1E',
                    'index': 'n'
                }
            ],
            'index': 'n',
            'irrep': '1Eg',
            'terms': [{'corepresentation': '1E', 'index': 'n', 'multiplicity': 1}]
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
                    'corepresentation': 'A'
                }
            ],
            'irrep': 'Au',
            'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'cases': [
                        {
                            'N': Rational(1,1),
                            'condition': 'always',
                            'partners': [
                                {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                            ]
                        }
                    ],
                    'copy': 1,
                    'corepresentation': '1E',
                    'index': 'n'
                }
            ],
            'index': 'n',
            'irrep': '1Eu',
            'terms': [{'corepresentation': '1E', 'index': 'n', 'multiplicity': 1}]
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
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 1},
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
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'index': '1', 'irrep': '1Eu', 'kappa': 1},
                    'index': '1',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 2}
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'index': '1', 'irrep': '1Eg', 'kappa': 1},
                    'index': '1',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 2}
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'index': '2', 'irrep': '1Eg', 'kappa': 1},
                    'index': '2',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 2}
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 1},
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
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'index': '1', 'irrep': '1Eu', 'kappa': 1},
                    'index': '1',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 2}
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'index': '2', 'irrep': '1Eu', 'kappa': 1},
                    'index': '2',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': -2}], 'mu': 2}
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'index': '3', 'irrep': '1Eu', 'kappa': 1},
                    'index': '3',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 2}
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'index': '1', 'irrep': '1Eg', 'kappa': 1},
                    'index': '1',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 2}
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'index': '2', 'irrep': '1Eg', 'kappa': 1},
                    'index': '2',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 2}
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'index': '3', 'irrep': '1Eg', 'kappa': 1},
                    'index': '3',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 2}
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'index': '4', 'irrep': '1Eg', 'kappa': 1},
                    'index': '4',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 2}
                    ]
                }
            ],
            'vector_count': 25
        },
        'from': 'rotation/Cinfh#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            [{'corepresentation': 'A', 'multiplicity': 1}],
            [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 1, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 2, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 3, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 4, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 4, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 5, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 4, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 5, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 6, 'multiplicity': 1}
            ]
        ],
        'rule': 'D^(J,p) | C_infh(C_inf) = A + sum_{n=1..J} 1E_n 2E_n   [independent of p]',
        'u': [
            [{'corepresentation': 'A', 'multiplicity': 1}],
            [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 1, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 2, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 3, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 4, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 4, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 5, 'multiplicity': 1}
            ],
            [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 1, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 2, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 3, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 4, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 5, 'multiplicity': 1},
                {'corepresentation': '1E', 'index': 6, 'multiplicity': 1}
            ]
        ]
    },
    'subduction_o3': 'rotation/Cinf#/subduction_o3',
    'subgroup_classes': {
        'classes': 'rotation/Cinfh#/subduction_subgroups',
        'continuous': [
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'C_infh(C_inf)',
                'record': 'rotation/Cinf#',
                'symbol': 'C_inf'
            }
        ],
        'edges': [{'lower': 'Cinf', 'upper': 'Cinfh-Cinf'}],
        'finite': [
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'C_infh(C_inf)',
                'record': 'rotation/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'C_infh(C_inf)',
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'C_infh(C_inf)',
                'record': 'rotation/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'C_infh(C_inf)',
                'record': 'rotation/C4#',
                'symbol': 'C_4'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'C_infh(C_inf)',
                'record': 'rotation/C5#',
                'symbol': 'C_5'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'C_infh(C_inf)',
                'record': 'rotation/C6#',
                'symbol': 'C_6'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'C_infh(C_inf)',
                'record': 'rotation/C7#',
                'symbol': 'C_7'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'C_infh(C_inf)',
                'record': 'rotation/C8#',
                'symbol': 'C_8'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'C_infh(C_inf)',
                'record': 'rotation/C9#',
                'symbol': 'C_9'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'C_infh(C_inf)',
                'record': 'rotation/C10#',
                'symbol': 'C_10'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'C_infh(C_inf)',
                'record': 'rotation/C11#',
                'symbol': 'C_11'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'C_infh(C_inf)',
                'record': 'rotation/C12#',
                'symbol': 'C_12'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/S2-C1#',
                'symbol': 'S_2(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/S4-C2#',
                'symbol': 'S_4(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/S6-C3#',
                'symbol': 'S_6(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/S8-C4#',
                'symbol': 'S_8(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/S10-C5#',
                'symbol': 'S_10(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/S12-C6#',
                'symbol': 'S_12(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/S14-C7#',
                'symbol': 'S_14(C_7)',
                'unitary': {'N': 7, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/S16-C8#',
                'symbol': 'S_16(C_8)',
                'unitary': {'N': 8, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/S18-C9#',
                'symbol': 'S_18(C_9)',
                'unitary': {'N': 9, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/S20-C10#',
                'symbol': 'S_20(C_10)',
                'unitary': {'N': 10, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/S22-C11#',
                'symbol': 'S_22(C_11)',
                'unitary': {'N': 11, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/S24-C12#',
                'symbol': 'S_24(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/C1h-C1#',
                'symbol': 'C_1h(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/C3h-C3#',
                'symbol': 'C_3h(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/C4h-C4#',
                'symbol': 'C_4h(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/C5h-C5#',
                'symbol': 'C_5h(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/C6h-C6#',
                'symbol': 'C_6h(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/C7h-C7#',
                'symbol': 'C_7h(C_7)',
                'unitary': {'N': 7, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/C8h-C8#',
                'symbol': 'C_8h(C_8)',
                'unitary': {'N': 8, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/C9h-C9#',
                'symbol': 'C_9h(C_9)',
                'unitary': {'N': 9, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/C10h-C10#',
                'symbol': 'C_10h(C_10)',
                'unitary': {'N': 10, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/C11h-C11#',
                'symbol': 'C_11h(C_11)',
                'unitary': {'N': 11, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'C_infh(C_inf)',
                'record': 'magnetic/C12h-C12#',
                'symbol': 'C_12h(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A',
            'symmetrized_cube': [{'corepresentation': 'A', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': '1E',
            'index': 'n',
            'symmetrized_cube': [
                {'corepresentation': '1E', 'index': 'n', 'multiplicity': 1},
                {'corepresentation': '1E', 'index': '3n', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E', 'index': '2n', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/Cinf#/character_functions/irrep_families',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 5, '1,2': 4, '1,3': 14, '2,1': 4, '2,2': 18, '3,1': 14},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 4, '1,3': 14, '2,1': 4, '2,2': 18, '3,1': 14},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 8, '1,3': 6, '2,1': 4, '2,2': 18, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 8, '2,2': 18, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1',
            'level': '1E',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1, 0, 2]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 1, 2]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [1, 0, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 10, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 10, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '2',
            'level': '1E',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 2]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 2]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 2]}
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
            'index': '3',
            'level': '1E',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 0, 0, 2]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 2]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 0, 0, 2]}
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
            'index': '4',
            'level': '1E',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 2]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 2]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 12, '1,2': 12, '1,3': 30, '2,1': 12, '2,2': 38, '3,1': 30},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 12, '1,3': 30, '2,1': 12, '2,2': 38, '3,1': 30},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 20, '1,3': 16, '2,1': 12, '2,2': 38, '3,1': 16},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 12, '1,3': 16, '2,1': 20, '2,2': 38, '3,1': 16},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [2, 2, 2]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [2, 3, 4]},
                'polar_even': {'denominator': [2, 2], 'numerator': [2, 3, 4]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [2, 2, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 21, '1,2': 30, '1,3': 60, '2,1': 30, '2,2': 74, '3,1': 60},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 21, '1,2': 30, '1,3': 60, '2,1': 30, '2,2': 74, '3,1': 60},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 16, '1,2': 38, '1,3': 44, '2,1': 30, '2,2': 74, '3,1': 44},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 16, '1,2': 30, '1,3': 44, '2,1': 38, '2,2': 74, '3,1': 44},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [1, 2], 'numerator': [3, 4, 4, 2, 2]},
                'axial_odd': {'denominator': [2, 2], 'numerator': [3, 6, 8, 4, 4]},
                'polar_even': {'denominator': [2, 2], 'numerator': [3, 6, 8, 4, 4]},
                'polar_odd': {'denominator': [1, 2], 'numerator': [3, 4, 4, 2, 2]}
            }
        }
    ]
}
