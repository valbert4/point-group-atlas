# Th-T (T_h(T)): data/json/Th-T.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['A', '1E', 'T'],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': 'A',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/T#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E',
                'couplings': [
                    {
                        'c': '1E',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/T#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': 'T',
                'couplings': [
                    {
                        'c': 'T',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/T#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E',
                'b': '1E',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A',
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
                        'c': 'A',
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
                        'c': '1E',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E',
                'b': 'T',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'T',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 3},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'T',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {
                                        'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 1,
                                        'k': 2
                                    },
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12))), 'i': 1, 'k': 3},
                                    {
                                        'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                        'i': 2,
                                        'k': 3
                                    }
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'T',
                'b': 'T',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/T#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': '1E',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/T#/clebsch_gordan/products/9/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/T#/clebsch_gordan/products/9/couplings/3',
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'c': 'T',
                        'kappa': 2,
                        'phase': '1',
                        'pointer': 'rotation/T#/clebsch_gordan/products/9/couplings/4',
                        'separation': 'exchange-antisymmetric'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [
            [Rational(1,1), Rational(1,1), Rational(1,1)],
            [Rational(2,1), Rational(-1,1), Rational(2,1)],
            [Rational(3,1), Rational(0,1), Rational(-1,1)]
        ],
        'classes': [['E'], ['C3', 'C32'], ['C2']],
        'rows': [['A'], ['1E', '2E'], ['T']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A'
        },
        {'case': 'c', 'indicator': 0, 'irrep': '1E', 'partner': '2E'},
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'T'
        }
    ],
    'frame': {
        'matrix': [
            [Rational(1,1), Rational(0,1), Rational(0,1)],
            [Rational(0,1), Rational(1,1), Rational(0,1)],
            [Rational(0,1), Rational(0,1), Rational(1,1)]
        ],
        'node': 'n10'
    },
    'fusion': {
        'corepresentations': ['A', '1E', 'T'],
        'products': [
            {'a': 'A', 'b': 'A', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E', 'terms': [{'corepresentation': '1E', 'multiplicity': 1}]},
            {'a': 'A', 'b': 'T', 'terms': [{'corepresentation': 'T', 'multiplicity': 1}]},
            {
                'a': '1E',
                'b': '1E',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E', 'multiplicity': 1}
                ]
            },
            {'a': '1E', 'b': 'T', 'terms': [{'corepresentation': 'T', 'multiplicity': 2}]},
            {
                'a': 'T',
                'b': 'T',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 1},
                    {'corepresentation': '1E', 'multiplicity': 1},
                    {'corepresentation': 'T', 'multiplicity': 2}
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/Th#',
        'H': 'rotation/T#',
        'abstract_type': 'rotation/Th#/group/abstract_type',
        'allowed_properties': [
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
        'centralizer': {'normalizer_index': 24, 'symbol': "C_i1'"},
        'gap_smallgroup_id': 'rotation/Th#/group/gap_smallgroup_id',
        'hermann_mauguin': "m'-3'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/T#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/Th#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/Th#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/T#'
            }
        },
        'magnetic_type': 'III',
        'node': 'n10',
        'normalizer': {'index': 4, 'symbol': "O_h1'"},
        'preimage': 'magnetic-double/2Th-T#',
        'symbol': 'T_h(T)',
        'symmetry_number': 'rotation/Th#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/Th#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '1'}], 'degree': 1}],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            },
            {
                'case': 'c',
                'complete': True,
                'corepresentation': '1E',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '3,0'},
                            {'e': Rational(1,1), 'exponents': '0,3'}
                        ],
                        'degree': 3
                    },
                    {
                        'components': [{'exponents': '3,0', 'q': [1, 1]}, {'exponents': '0,3', 'q': [-1, 1]}],
                        'degree': 3,
                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                    }
                ],
                'hilbert_series': {'denominator': [2, 3], 'numerator': [1, 0, 0, 1]}
            },
            {
                'case': 'a',
                'complete': True,
                'conjugator': 'rotation/T#/subduction_unitary/levels/0/chain/image/conjugator',
                'corepresentation': 'T',
                'dim': 3,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                    {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 3},
                    {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 4},
                    {'components': [{'e': Rational(1,1), 'generator': 4}], 'degree': 6}
                ],
                'hilbert_series': {
                    'denominator': 'rotation/T#/subduction_unitary/levels/0/symmetric/generating_function/denominator',
                    'numerator': 'rotation/T#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients'
                },
                'ring': 'rotation/T#/invariants'
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/g/table/0/Ag'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/u/table/1/Ag'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/g/table/2/Ag'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/u/table/3/Ag'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/g/table/4/Ag'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/u/table/0/Ag'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/g/table/1/Ag'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/u/table/2/Ag'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/g/table/3/Ag'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/u/table/4/Ag'
            },
            {
                'J': 0,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/g/table/0/Au'
            },
            {
                'J': 1,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/u/table/1/Au'
            },
            {
                'J': 2,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/g/table/2/Au'
            },
            {
                'J': 3,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/u/table/3/Au'
            },
            {
                'J': 4,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/g/table/4/Au'
            },
            {
                'J': 0,
                'kind': 'magnetic',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/u/table/0/Au'
            },
            {
                'J': 1,
                'kind': 'magnetic',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/g/table/1/Au'
            },
            {
                'J': 2,
                'kind': 'magnetic',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/u/table/2/Au'
            },
            {
                'J': 3,
                'kind': 'magnetic',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/g/table/3/Au'
            },
            {
                'J': 4,
                'kind': 'magnetic',
                'multiplicity': 'rotation/Th#/subduction_o3/parities/u/table/4/Au'
            }
        ],
        'rings': {
            'axial_even': 'rotation/T#/invariants',
            'axial_odd': 'rotation/Th#/invariants',
            'polar_even': 'rotation/Th#/invariants',
            'polar_odd': 'rotation/T#/invariants'
        },
        'two_vectors': {
            'counts': 'rotation/Th#/invariants/vector_pairs/0/counts',
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': 'rotation/Th#/invariants/vector_pairs/0/polynomials'
        },
        'vector_pairs': [
            {
                'counts': 'rotation/Th#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/Th#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/Th#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': 'rotation/Th#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/Th#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/Th#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/Th#/invariants/vector_pairs/2/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/Th#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': 'rotation/Th#/invariants/vector_pairs/2/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/Th#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 1},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 3},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 4},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 9},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 4},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 9},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {
                                '0,0,1;1,1,0': Rational(1,1),
                                '0,1,0;1,0,1': Rational(1,1),
                                '1,0,0;0,1,1': Rational(1,1)
                            }
                        ]
                    },
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/Th#/invariants/vector_pairs/1/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/Th#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/Th#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 1},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 3},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 4},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 9},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 4},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 9},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['axial_even', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {
                                '0,0,1;1,1,0': Rational(1,1),
                                '0,1,0;1,0,1': Rational(1,1),
                                '1,0,0;0,1,1': Rational(1,1)
                            }
                        ]
                    },
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/Th#/invariants/vector_pairs/2/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/Th#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/Th#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/Th-T.json.gz',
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
                    'electric': {'count': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [1, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [4, 6], 'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [4, 6], 'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'blocks': ['1E', '2E'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1E',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': '1Eg', 'multiplicity': 1},
                        {'irrep': 'Au', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 0,
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 0,
                    'octupolar': 1,
                    'operator_span': 0,
                    'splits_first_order': {
                        'electric': [2],
                        'electric-toroidal': [0],
                        'magnetic': [2],
                        'magnetic-toroidal': [0]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 1, 3]},
                    'electric-toroidal': {'count': [1, 0, 0, 1, 1]},
                    'magnetic': {'count': [1, 0, 2, 1, 3]},
                    'magnetic-toroidal': {'count': [1, 0, 0, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [4, 6], 'numerator': [1, 0, 2, 1, 2, 0, 1, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [4, 6], 'numerator': [1, 0, 0, 1, 0, 2, 1, 2, 0, 1]},
                    'magnetic': {'denominator': [4, 6], 'numerator': [1, 0, 2, 1, 2, 0, 1, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [4, 6], 'numerator': [1, 0, 0, 1, 0, 2, 1, 2, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 3,
                'kramers': False,
                'level': 'T',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': '1Eg', 'multiplicity': 1},
                        {'irrep': 'Tg', 'multiplicity': 1},
                        {'irrep': 'Tu', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [1, 2],
                        'electric-toroidal': [1, 2],
                        'magnetic': [1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 3, 2, 5]},
                    'electric-toroidal': {'count': [0, 1, 1, 3, 2]},
                    'magnetic': {'count': [1, 1, 3, 2, 5]},
                    'magnetic-toroidal': {'count': [0, 1, 1, 3, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 1, 1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 1, 1, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [1, 1, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 1, 1, 1]}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': '1Eg', 'multiplicity': 1},
                        {'irrep': 'Tg', 'multiplicity': 1},
                        {'irrep': 'Tu', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [1, 2],
                        'electric-toroidal': [1, 2],
                        'magnetic': [1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 3, 2, 5]},
                    'electric-toroidal': {'count': [0, 1, 1, 3, 2]},
                    'magnetic': {'count': [1, 1, 3, 2, 5]},
                    'magnetic-toroidal': {'count': [0, 1, 1, 3, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 1, 1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 1, 1, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [1, 1, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 1, 1, 1]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 2},
                        {'irrep': '1Eg', 'multiplicity': 2},
                        {'irrep': 'Tg', 'multiplicity': 3},
                        {'irrep': 'Au', 'multiplicity': 1},
                        {'irrep': 'Tu', 'multiplicity': 3}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 9,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 3, 7, 7, 12]},
                    'electric-toroidal': {'count': [1, 3, 3, 8, 7]},
                    'magnetic': {'count': [2, 3, 7, 7, 12]},
                    'magnetic-toroidal': {'count': [1, 3, 3, 8, 7]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [2, 3, 5, 4, 5, 2, 3, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [1, 3, 2, 5, 4, 5, 3, 2]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [2, 3, 5, 4, 5, 2, 3, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [1, 3, 2, 5, 4, 5, 3, 2]}
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': '1E',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'irrep': '1Eg', 'multiplicity': 1},
                {'irrep': 'Au', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': 'T',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'irrep': '1Eg', 'multiplicity': 1},
                {'irrep': 'Tg', 'multiplicity': 1},
                {'irrep': 'Tu', 'multiplicity': 1}
            ]
        }
    ],
    'orbifold': {
        'G': 'rotation/Th#/orbifold',
        'H': 'rotation/T#/orbifold',
        'images': {
            'axial_even': 'rotation/T#/orbifold',
            'axial_odd': 'rotation/Th#/orbifold',
            'polar_even': 'rotation/Th#/orbifold',
            'polar_odd': 'rotation/T#/orbifold'
        }
    },
    'permutation_representations': 'rotation/Th#/permutation_representations',
    'representative': 12,
    'schema': 'point-group-atlas/magnetic/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'C3', 'elements': [1, 2, 3, 4], 'sign': 1},
        {'class': 'C32', 'elements': [5, 6, 7, 8], 'sign': 1},
        {'class': 'C2', 'elements': [9, 10, 11], 'sign': 1},
        {'class': 'i', 'elements': [12], 'sign': -1},
        {'class': 'S6', 'elements': [13, 14, 15, 16], 'sign': -1},
        {'class': 'S65', 'elements': [17, 18, 19, 20], 'sign': -1},
        {'class': 'sh', 'elements': [21, 22, 23], 'sign': -1}
    ],
    'splitting': [
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'Ag',
            'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1Eg',
            'terms': [{'corepresentation': '1E', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'T',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 3, 'terms': [{'e': Rational(1,1), 'i': 3}]}
                    ]
                }
            ],
            'irrep': 'Tg',
            'terms': [{'corepresentation': 'T', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'Au',
            'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1Eu',
            'terms': [{'corepresentation': '1E', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'T',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]},
                        {'mu': 3, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 3}]}
                    ]
                }
            ],
            'irrep': 'Tu',
            'terms': [{'corepresentation': 'T', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'J_max': 10,
            'J_min': 0,
            'block_count': 51,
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
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tu', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': -1, 'q': [1, 1]}, {'m': 1, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [{'e': Rational(-1,1), 'm': -1}, {'e': Rational(-1,1), 'm': 1}],
                            'mu': 2
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'irrep': '1Eg', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -2},
                                {'e': (Rational(-2,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,3))), 'm': 0},
                                {'e': Rational(1,1), 'm': 2}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -2},
                                {'e': (Rational(2,1) + Rational(4,1)*exp(2*pi*I*Rational(1,3))), 'm': 0},
                                {'e': Rational(1,1), 'm': 2}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tg', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': -1, 'q': [1, 1]}, {'m': 1, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [{'e': Rational(1,1), 'm': -1}, {'e': Rational(-1,1), 'm': 1}],
                            'mu': 2
                        },
                        {
                            'components': [{'m': -2, 'q': [1, 1]}, {'m': 2, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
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
                            'components': [{'e': Rational(1,1), 'm': -2}, {'e': Rational(-1,1), 'm': 2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tu', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': -3, 'q': [1, 1]}, {'m': 3, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -3},
                                {'e': Rational(15,1), 'm': -1},
                                {'e': Rational(15,1), 'm': 1},
                                {'e': Rational(1,1), 'm': 3}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [{'m': -2, 'q': [3, 1]}, {'m': 0, 'q': [-10, 1]}, {'m': 2, 'q': [3, 1]}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tu', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': -1, 'q': [1, 1]}, {'m': 1, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -3},
                                {'e': Rational(1,1), 'm': -1},
                                {'e': Rational(1,1), 'm': 1},
                                {'e': Rational(-1,1), 'm': 3}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [{'m': -2, 'q': [1, 1]}, {'m': 0, 'q': [2, 1]}, {'m': 2, 'q': [1, 1]}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -4},
                                {'e': Rational(14,1), 'm': 0},
                                {'e': Rational(1,1), 'm': 4}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'irrep': '1Eg', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -4},
                                {'e': (Rational(4,1) + Rational(8,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': Rational(-10,1), 'm': 0},
                                {'e': (Rational(4,1) + Rational(8,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(1,1), 'm': 4}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -4},
                                {'e': (Rational(-4,1) + Rational(-8,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': Rational(-10,1), 'm': 0},
                                {'e': (Rational(-4,1) + Rational(-8,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(1,1), 'm': 4}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tg', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': -3, 'q': [1, 1]}, {'m': 3, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-3,1), 'm': -3},
                                {'e': Rational(-7,1), 'm': -1},
                                {'e': Rational(7,1), 'm': 1},
                                {'e': Rational(3,1), 'm': 3}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -4, 'q': [1, 1]},
                                {'m': -2, 'q': [-14, 1]},
                                {'m': 2, 'q': [14, 1]},
                                {'m': 4, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tg', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': -1, 'q': [1, 1]}, {'m': 1, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -3},
                                {'e': Rational(-3,1), 'm': -1},
                                {'e': Rational(3,1), 'm': 1},
                                {'e': Rational(-1,1), 'm': 3}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -4, 'q': [1, 1]},
                                {'m': -2, 'q': [2, 1]},
                                {'m': 2, 'q': [-2, 1]},
                                {'m': 4, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'irrep': '1Eu', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -4},
                                {'e': (Rational(-2,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': (Rational(2,1) + Rational(4,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(-1,1), 'm': 4}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -4},
                                {'e': (Rational(2,1) + Rational(4,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': (Rational(-2,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(-1,1), 'm': 4}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tu', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': -5, 'q': [1, 1]}, {'m': 5, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -5},
                                {'e': Rational(-45,1), 'm': -3},
                                {'e': Rational(-210,1), 'm': -1},
                                {'e': Rational(-210,1), 'm': 1},
                                {'e': Rational(-45,1), 'm': 3},
                                {'e': Rational(-1,1), 'm': 5}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -4, 'q': [5, 1]},
                                {'m': -2, 'q': [-60, 1]},
                                {'m': 0, 'q': [126, 1]},
                                {'m': 2, 'q': [-60, 1]},
                                {'m': 4, 'q': [5, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tu', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': -3, 'q': [1, 1]}, {'m': 3, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -5},
                                {'e': Rational(13,1), 'm': -3},
                                {'e': Rational(-14,1), 'm': -1},
                                {'e': Rational(-14,1), 'm': 1},
                                {'e': Rational(13,1), 'm': 3},
                                {'e': Rational(1,1), 'm': 5}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -4, 'q': [3, 1]},
                                {'m': -2, 'q': [-4, 1]},
                                {'m': 0, 'q': [-14, 1]},
                                {'m': 2, 'q': [-4, 1]},
                                {'m': 4, 'q': [3, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tu', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': -1, 'q': [1, 1]}, {'m': 1, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -5},
                                {'e': Rational(3,1), 'm': -3},
                                {'e': Rational(-2,1), 'm': -1},
                                {'e': Rational(-2,1), 'm': 1},
                                {'e': Rational(3,1), 'm': 3},
                                {'e': Rational(-1,1), 'm': 5}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -4, 'q': [1, 1]},
                                {'m': -2, 'q': [4, 1]},
                                {'m': 0, 'q': [6, 1]},
                                {'m': 2, 'q': [4, 1]},
                                {'m': 4, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -6},
                                {'e': Rational(-33,1), 'm': -2},
                                {'e': Rational(-33,1), 'm': 2},
                                {'e': Rational(1,1), 'm': 6}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -4},
                                {'e': Rational(-2,1), 'm': 0},
                                {'e': Rational(1,1), 'm': 4}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'irrep': '1Eg', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -6},
                                {'e': (Rational(-2,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,3))), 'm': -4},
                                {'e': Rational(15,1), 'm': -2},
                                {'e': (Rational(-28,1) + Rational(-56,1)*exp(2*pi*I*Rational(1,3))), 'm': 0},
                                {'e': Rational(15,1), 'm': 2},
                                {'e': (Rational(-2,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,3))), 'm': 4},
                                {'e': Rational(1,1), 'm': 6}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -6},
                                {'e': (Rational(2,1) + Rational(4,1)*exp(2*pi*I*Rational(1,3))), 'm': -4},
                                {'e': Rational(15,1), 'm': -2},
                                {'e': (Rational(28,1) + Rational(56,1)*exp(2*pi*I*Rational(1,3))), 'm': 0},
                                {'e': Rational(15,1), 'm': 2},
                                {'e': (Rational(2,1) + Rational(4,1)*exp(2*pi*I*Rational(1,3))), 'm': 4},
                                {'e': Rational(1,1), 'm': 6}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tg', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': -5, 'q': [1, 1]}, {'m': 5, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(5,1), 'm': -5},
                                {'e': Rational(55,1), 'm': -3},
                                {'e': Rational(66,1), 'm': -1},
                                {'e': Rational(-66,1), 'm': 1},
                                {'e': Rational(-55,1), 'm': 3},
                                {'e': Rational(-5,1), 'm': 5}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -6, 'q': [1, 1]},
                                {'m': -4, 'q': [-44, 1]},
                                {'m': -2, 'q': [165, 1]},
                                {'m': 2, 'q': [-165, 1]},
                                {'m': 4, 'q': [44, 1]},
                                {'m': 6, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tg', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': -3, 'q': [1, 1]}, {'m': 3, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-3,1), 'm': -5},
                                {'e': Rational(-1,1), 'm': -3},
                                {'e': Rational(18,1), 'm': -1},
                                {'e': Rational(-18,1), 'm': 1},
                                {'e': Rational(1,1), 'm': 3},
                                {'e': Rational(3,1), 'm': 5}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -6, 'q': [1, 1]},
                                {'m': -4, 'q': [-12, 1]},
                                {'m': -2, 'q': [-27, 1]},
                                {'m': 2, 'q': [27, 1]},
                                {'m': 4, 'q': [12, 1]},
                                {'m': 6, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tg', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': -1, 'q': [1, 1]}, {'m': 1, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -5},
                                {'e': Rational(-5,1), 'm': -3},
                                {'e': Rational(10,1), 'm': -1},
                                {'e': Rational(-10,1), 'm': 1},
                                {'e': Rational(5,1), 'm': 3},
                                {'e': Rational(-1,1), 'm': 5}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -6, 'q': [1, 1]},
                                {'m': -4, 'q': [4, 1]},
                                {'m': -2, 'q': [5, 1]},
                                {'m': 2, 'q': [-5, 1]},
                                {'m': 4, 'q': [-4, 1]},
                                {'m': 6, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -6},
                                {'e': Rational(13,1), 'm': -2},
                                {'e': Rational(-13,1), 'm': 2},
                                {'e': Rational(-1,1), 'm': 6}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'irrep': '1Eu', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -6},
                                {'e': (Rational(4,1) + Rational(8,1)*exp(2*pi*I*Rational(1,3))), 'm': -4},
                                {'e': Rational(-11,1), 'm': -2},
                                {'e': Rational(11,1), 'm': 2},
                                {'e': (Rational(-4,1) + Rational(-8,1)*exp(2*pi*I*Rational(1,3))), 'm': 4},
                                {'e': Rational(-1,1), 'm': 6}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -6},
                                {'e': (Rational(-4,1) + Rational(-8,1)*exp(2*pi*I*Rational(1,3))), 'm': -4},
                                {'e': Rational(-11,1), 'm': -2},
                                {'e': Rational(11,1), 'm': 2},
                                {'e': (Rational(4,1) + Rational(8,1)*exp(2*pi*I*Rational(1,3))), 'm': 4},
                                {'e': Rational(-1,1), 'm': 6}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tu', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': -7, 'q': [1, 1]}, {'m': 7, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -7},
                                {'e': Rational(91,1), 'm': -5},
                                {'e': Rational(1001,1), 'm': -3},
                                {'e': Rational(3003,1), 'm': -1},
                                {'e': Rational(3003,1), 'm': 1},
                                {'e': Rational(1001,1), 'm': 3},
                                {'e': Rational(91,1), 'm': 5},
                                {'e': Rational(1,1), 'm': 7}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -6, 'q': [7, 1]},
                                {'m': -4, 'q': [-182, 1]},
                                {'m': -2, 'q': [1001, 1]},
                                {'m': 0, 'q': [-1716, 1]},
                                {'m': 2, 'q': [1001, 1]},
                                {'m': 4, 'q': [-182, 1]},
                                {'m': 6, 'q': [7, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tu', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': -5, 'q': [1, 1]}, {'m': 5, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -7},
                                {'e': Rational(-43,1), 'm': -5},
                                {'e': Rational(-121,1), 'm': -3},
                                {'e': Rational(165,1), 'm': -1},
                                {'e': Rational(165,1), 'm': 1},
                                {'e': Rational(-121,1), 'm': 3},
                                {'e': Rational(-43,1), 'm': 5},
                                {'e': Rational(-1,1), 'm': 7}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -6, 'q': [5, 1]},
                                {'m': -4, 'q': [-50, 1]},
                                {'m': -2, 'q': [11, 1]},
                                {'m': 0, 'q': [132, 1]},
                                {'m': 2, 'q': [11, 1]},
                                {'m': 4, 'q': [-50, 1]},
                                {'m': 6, 'q': [5, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tu', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': -3, 'q': [1, 1]}, {'m': 3, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -7},
                                {'e': Rational(11,1), 'm': -5},
                                {'e': Rational(-39,1), 'm': -3},
                                {'e': Rational(27,1), 'm': -1},
                                {'e': Rational(27,1), 'm': 1},
                                {'e': Rational(-39,1), 'm': 3},
                                {'e': Rational(11,1), 'm': 5},
                                {'e': Rational(1,1), 'm': 7}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -6, 'q': [3, 1]},
                                {'m': -4, 'q': [2, 1]},
                                {'m': -2, 'q': [-19, 1]},
                                {'m': 0, 'q': [-36, 1]},
                                {'m': 2, 'q': [-19, 1]},
                                {'m': 4, 'q': [2, 1]},
                                {'m': 6, 'q': [3, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tu', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'m': -1, 'q': [1, 1]}, {'m': 1, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -7},
                                {'e': Rational(5,1), 'm': -5},
                                {'e': Rational(-9,1), 'm': -3},
                                {'e': Rational(5,1), 'm': -1},
                                {'e': Rational(5,1), 'm': 1},
                                {'e': Rational(-9,1), 'm': 3},
                                {'e': Rational(5,1), 'm': 5},
                                {'e': Rational(-1,1), 'm': 7}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -6, 'q': [1, 1]},
                                {'m': -4, 'q': [6, 1]},
                                {'m': -2, 'q': [15, 1]},
                                {'m': 0, 'q': [20, 1]},
                                {'m': 2, 'q': [15, 1]},
                                {'m': 4, 'q': [6, 1]},
                                {'m': 6, 'q': [1, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -8},
                                {'e': Rational(28,1), 'm': -4},
                                {'e': Rational(198,1), 'm': 0},
                                {'e': Rational(28,1), 'm': 4},
                                {'e': Rational(1,1), 'm': 8}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'irrep': '1Eg', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -8},
                                {'e': Rational(-20,1), 'm': -4},
                                {'e': (Rational(64,1) + Rational(128,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': Rational(-90,1), 'm': 0},
                                {'e': (Rational(64,1) + Rational(128,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(-20,1), 'm': 4},
                                {'e': Rational(1,1), 'm': 8}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -8},
                                {'e': Rational(-20,1), 'm': -4},
                                {'e': (Rational(-64,1) + Rational(-128,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': Rational(-90,1), 'm': 0},
                                {'e': (Rational(-64,1) + Rational(-128,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(-20,1), 'm': 4},
                                {'e': Rational(1,1), 'm': 8}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'irrep': '1Eg', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -8},
                                {
                                    'e': (Rational(-128,1)*exp(2*pi*I*Rational(1,12)) + Rational(64,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -6
                                },
                                {'e': (Rational(364,1)*exp(2*pi*I*Rational(1,4))), 'm': -4},
                                {'e': (Rational(-858,1)*exp(2*pi*I*Rational(1,4))), 'm': 0},
                                {'e': (Rational(364,1)*exp(2*pi*I*Rational(1,4))), 'm': 4},
                                {
                                    'e': (Rational(-128,1)*exp(2*pi*I*Rational(1,12)) + Rational(64,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 6
                                },
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 8}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -8},
                                {
                                    'e': (Rational(-128,1)*exp(2*pi*I*Rational(1,12)) + Rational(64,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -6
                                },
                                {'e': (Rational(-364,1)*exp(2*pi*I*Rational(1,4))), 'm': -4},
                                {'e': (Rational(858,1)*exp(2*pi*I*Rational(1,4))), 'm': 0},
                                {'e': (Rational(-364,1)*exp(2*pi*I*Rational(1,4))), 'm': 4},
                                {
                                    'e': (Rational(-128,1)*exp(2*pi*I*Rational(1,12)) + Rational(64,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 6
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 8}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tg', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': -7, 'q': [1, 1]}, {'m': 7, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-7,1), 'm': -7},
                                {'e': Rational(-175,1), 'm': -5},
                                {'e': Rational(-819,1), 'm': -3},
                                {'e': Rational(-715,1), 'm': -1},
                                {'e': Rational(715,1), 'm': 1},
                                {'e': Rational(819,1), 'm': 3},
                                {'e': Rational(175,1), 'm': 5},
                                {'e': Rational(7,1), 'm': 7}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -8, 'q': [1, 1]},
                                {'m': -6, 'q': [-90, 1]},
                                {'m': -4, 'q': [910, 1]},
                                {'m': -2, 'q': [-2002, 1]},
                                {'m': 2, 'q': [2002, 1]},
                                {'m': 4, 'q': [-910, 1]},
                                {'m': 6, 'q': [90, 1]},
                                {'m': 8, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tg', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': -5, 'q': [1, 1]}, {'m': 5, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(5,1), 'm': -7},
                                {'e': Rational(45,1), 'm': -5},
                                {'e': Rational(-39,1), 'm': -3},
                                {'e': Rational(-143,1), 'm': -1},
                                {'e': Rational(143,1), 'm': 1},
                                {'e': Rational(39,1), 'm': 3},
                                {'e': Rational(-45,1), 'm': 5},
                                {'e': Rational(-5,1), 'm': 7}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -8, 'q': [1, 1]},
                                {'m': -6, 'q': [-42, 1]},
                                {'m': -4, 'q': [78, 1]},
                                {'m': -2, 'q': [286, 1]},
                                {'m': 2, 'q': [-286, 1]},
                                {'m': 4, 'q': [-78, 1]},
                                {'m': 6, 'q': [42, 1]},
                                {'m': 8, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tg', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': -3, 'q': [1, 1]}, {'m': 3, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-3,1), 'm': -7},
                                {'e': Rational(5,1), 'm': -5},
                                {'e': Rational(17,1), 'm': -3},
                                {'e': Rational(-55,1), 'm': -1},
                                {'e': Rational(55,1), 'm': 1},
                                {'e': Rational(-17,1), 'm': 3},
                                {'e': Rational(-5,1), 'm': 5},
                                {'e': Rational(3,1), 'm': 7}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -8, 'q': [1, 1]},
                                {'m': -6, 'q': [-10, 1]},
                                {'m': -4, 'q': [-50, 1]},
                                {'m': -2, 'q': [-66, 1]},
                                {'m': 2, 'q': [66, 1]},
                                {'m': 4, 'q': [50, 1]},
                                {'m': 6, 'q': [10, 1]},
                                {'m': 8, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tg', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'m': -1, 'q': [1, 1]}, {'m': 1, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -7},
                                {'e': Rational(-7,1), 'm': -5},
                                {'e': Rational(21,1), 'm': -3},
                                {'e': Rational(-35,1), 'm': -1},
                                {'e': Rational(35,1), 'm': 1},
                                {'e': Rational(-21,1), 'm': 3},
                                {'e': Rational(7,1), 'm': 5},
                                {'e': Rational(-1,1), 'm': 7}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -8, 'q': [1, 1]},
                                {'m': -6, 'q': [6, 1]},
                                {'m': -4, 'q': [14, 1]},
                                {'m': -2, 'q': [14, 1]},
                                {'m': 2, 'q': [-14, 1]},
                                {'m': 4, 'q': [-14, 1]},
                                {'m': 6, 'q': [-6, 1]},
                                {'m': 8, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -8},
                                {'e': Rational(-34,1), 'm': -4},
                                {'e': Rational(34,1), 'm': 4},
                                {'e': Rational(-1,1), 'm': 8}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -6},
                                {'e': Rational(-3,1), 'm': -2},
                                {'e': Rational(3,1), 'm': 2},
                                {'e': Rational(-1,1), 'm': 6}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'irrep': '1Eu', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -8},
                                {'e': (Rational(-2,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,3))), 'm': -6},
                                {'e': Rational(14,1), 'm': -4},
                                {'e': (Rational(-26,1) + Rational(-52,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': (Rational(26,1) + Rational(52,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(-14,1), 'm': 4},
                                {'e': (Rational(2,1) + Rational(4,1)*exp(2*pi*I*Rational(1,3))), 'm': 6},
                                {'e': Rational(-1,1), 'm': 8}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -8},
                                {'e': (Rational(2,1) + Rational(4,1)*exp(2*pi*I*Rational(1,3))), 'm': -6},
                                {'e': Rational(14,1), 'm': -4},
                                {'e': (Rational(26,1) + Rational(52,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': (Rational(-26,1) + Rational(-52,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(-14,1), 'm': 4},
                                {'e': (Rational(-2,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,3))), 'm': 6},
                                {'e': Rational(-1,1), 'm': 8}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tu', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': -9, 'q': [1, 1]}, {'m': 9, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -9},
                                {'e': Rational(-153,1), 'm': -7},
                                {'e': Rational(-3060,1), 'm': -5},
                                {'e': Rational(-18564,1), 'm': -3},
                                {'e': Rational(-43758,1), 'm': -1},
                                {'e': Rational(-43758,1), 'm': 1},
                                {'e': Rational(-18564,1), 'm': 3},
                                {'e': Rational(-3060,1), 'm': 5},
                                {'e': Rational(-153,1), 'm': 7},
                                {'e': Rational(-1,1), 'm': 9}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -8, 'q': [9, 1]},
                                {'m': -6, 'q': [-408, 1]},
                                {'m': -4, 'q': [4284, 1]},
                                {'m': -2, 'q': [-15912, 1]},
                                {'m': 0, 'q': [24310, 1]},
                                {'m': 2, 'q': [-15912, 1]},
                                {'m': 4, 'q': [4284, 1]},
                                {'m': 6, 'q': [-408, 1]},
                                {'m': 8, 'q': [9, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tu', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': -7, 'q': [1, 1]}, {'m': 7, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -9},
                                {'e': Rational(89,1), 'm': -7},
                                {'e': Rational(820,1), 'm': -5},
                                {'e': Rational(1092,1), 'm': -3},
                                {'e': Rational(-2002,1), 'm': -1},
                                {'e': Rational(-2002,1), 'm': 1},
                                {'e': Rational(1092,1), 'm': 3},
                                {'e': Rational(820,1), 'm': 5},
                                {'e': Rational(89,1), 'm': 7},
                                {'e': Rational(1,1), 'm': 9}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -8, 'q': [7, 1]},
                                {'m': -6, 'q': [-168, 1]},
                                {'m': -4, 'q': [644, 1]},
                                {'m': -2, 'q': [104, 1]},
                                {'m': 0, 'q': [-1430, 1]},
                                {'m': 2, 'q': [104, 1]},
                                {'m': 4, 'q': [644, 1]},
                                {'m': 6, 'q': [-168, 1]},
                                {'m': 8, 'q': [7, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tu', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': -5, 'q': [1, 1]}, {'m': 5, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -9},
                                {'e': Rational(-41,1), 'm': -7},
                                {'e': Rational(-36,1), 'm': -5},
                                {'e': Rational(364,1), 'm': -3},
                                {'e': Rational(-286,1), 'm': -1},
                                {'e': Rational(-286,1), 'm': 1},
                                {'e': Rational(364,1), 'm': 3},
                                {'e': Rational(-36,1), 'm': 5},
                                {'e': Rational(-41,1), 'm': 7},
                                {'e': Rational(-1,1), 'm': 9}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -8, 'q': [5, 1]},
                                {'m': -6, 'q': [-40, 1]},
                                {'m': -4, 'q': [-84, 1]},
                                {'m': -2, 'q': [104, 1]},
                                {'m': 0, 'q': [286, 1]},
                                {'m': 2, 'q': [104, 1]},
                                {'m': 4, 'q': [-84, 1]},
                                {'m': 6, 'q': [-40, 1]},
                                {'m': 8, 'q': [5, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tu', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'m': -3, 'q': [1, 1]}, {'m': 3, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -9},
                                {'e': Rational(9,1), 'm': -7},
                                {'e': Rational(-60,1), 'm': -5},
                                {'e': Rational(116,1), 'm': -3},
                                {'e': Rational(-66,1), 'm': -1},
                                {'e': Rational(-66,1), 'm': 1},
                                {'e': Rational(116,1), 'm': 3},
                                {'e': Rational(-60,1), 'm': 5},
                                {'e': Rational(9,1), 'm': 7},
                                {'e': Rational(1,1), 'm': 9}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -8, 'q': [3, 1]},
                                {'m': -6, 'q': [8, 1]},
                                {'m': -4, 'q': [-12, 1]},
                                {'m': -2, 'q': [-72, 1]},
                                {'m': 0, 'q': [-110, 1]},
                                {'m': 2, 'q': [-72, 1]},
                                {'m': 4, 'q': [-12, 1]},
                                {'m': 6, 'q': [8, 1]},
                                {'m': 8, 'q': [3, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tu', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'m': -1, 'q': [1, 1]}, {'m': 1, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -9},
                                {'e': Rational(7,1), 'm': -7},
                                {'e': Rational(-20,1), 'm': -5},
                                {'e': Rational(28,1), 'm': -3},
                                {'e': Rational(-14,1), 'm': -1},
                                {'e': Rational(-14,1), 'm': 1},
                                {'e': Rational(28,1), 'm': 3},
                                {'e': Rational(-20,1), 'm': 5},
                                {'e': Rational(7,1), 'm': 7},
                                {'e': Rational(-1,1), 'm': 9}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -8, 'q': [1, 1]},
                                {'m': -6, 'q': [8, 1]},
                                {'m': -4, 'q': [28, 1]},
                                {'m': -2, 'q': [56, 1]},
                                {'m': 0, 'q': [70, 1]},
                                {'m': 2, 'q': [56, 1]},
                                {'m': 4, 'q': [28, 1]},
                                {'m': 6, 'q': [8, 1]},
                                {'m': 8, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -10},
                                {'e': Rational(-19,1), 'm': -6},
                                {'e': Rational(-494,1), 'm': -2},
                                {'e': Rational(-494,1), 'm': 2},
                                {'e': Rational(-19,1), 'm': 6},
                                {'e': Rational(1,1), 'm': 10}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -8},
                                {'e': Rational(12,1), 'm': -4},
                                {'e': Rational(-26,1), 'm': 0},
                                {'e': Rational(12,1), 'm': 4},
                                {'e': Rational(1,1), 'm': 8}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'irrep': '1Eg', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -10},
                                {'e': Rational(5,1), 'm': -6},
                                {'e': (Rational(-80,1) + Rational(-160,1)*exp(2*pi*I*Rational(1,3))), 'm': -4},
                                {'e': Rational(250,1), 'm': -2},
                                {'e': (Rational(-352,1) + Rational(-704,1)*exp(2*pi*I*Rational(1,3))), 'm': 0},
                                {'e': Rational(250,1), 'm': 2},
                                {'e': (Rational(-80,1) + Rational(-160,1)*exp(2*pi*I*Rational(1,3))), 'm': 4},
                                {'e': Rational(5,1), 'm': 6},
                                {'e': Rational(1,1), 'm': 10}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -10},
                                {'e': Rational(5,1), 'm': -6},
                                {'e': (Rational(80,1) + Rational(160,1)*exp(2*pi*I*Rational(1,3))), 'm': -4},
                                {'e': Rational(250,1), 'm': -2},
                                {'e': (Rational(352,1) + Rational(704,1)*exp(2*pi*I*Rational(1,3))), 'm': 0},
                                {'e': Rational(250,1), 'm': 2},
                                {'e': (Rational(80,1) + Rational(160,1)*exp(2*pi*I*Rational(1,3))), 'm': 4},
                                {'e': Rational(5,1), 'm': 6},
                                {'e': Rational(1,1), 'm': 10}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E',
                    'dim': 2,
                    'from': {'irrep': '1Eg', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'm': -10},
                                {'e': Rational(394,1), 'm': -8},
                                {'e': (Rational(1581,1) + Rational(3162,1)*exp(2*pi*I*Rational(1,3))), 'm': -6},
                                {'e': Rational(-4488,1), 'm': -4},
                                {'e': (Rational(-1326,1) + Rational(-2652,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': Rational(9724,1), 'm': 0},
                                {'e': (Rational(-1326,1) + Rational(-2652,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(-4488,1), 'm': 4},
                                {'e': (Rational(1581,1) + Rational(3162,1)*exp(2*pi*I*Rational(1,3))), 'm': 6},
                                {'e': Rational(394,1), 'm': 8},
                                {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'm': 10}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'm': -10},
                                {'e': Rational(394,1), 'm': -8},
                                {'e': (Rational(-1581,1) + Rational(-3162,1)*exp(2*pi*I*Rational(1,3))), 'm': -6},
                                {'e': Rational(-4488,1), 'm': -4},
                                {'e': (Rational(1326,1) + Rational(2652,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': Rational(9724,1), 'm': 0},
                                {'e': (Rational(1326,1) + Rational(2652,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(-4488,1), 'm': 4},
                                {'e': (Rational(-1581,1) + Rational(-3162,1)*exp(2*pi*I*Rational(1,3))), 'm': 6},
                                {'e': Rational(394,1), 'm': 8},
                                {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'm': 10}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tg', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': -9, 'q': [1, 1]}, {'m': 9, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(9,1), 'm': -9},
                                {'e': Rational(399,1), 'm': -7},
                                {'e': Rational(3876,1), 'm': -5},
                                {'e': Rational(11628,1), 'm': -3},
                                {'e': Rational(8398,1), 'm': -1},
                                {'e': Rational(-8398,1), 'm': 1},
                                {'e': Rational(-11628,1), 'm': 3},
                                {'e': Rational(-3876,1), 'm': 5},
                                {'e': Rational(-399,1), 'm': 7},
                                {'e': Rational(-9,1), 'm': 9}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -10, 'q': [1, 1]},
                                {'m': -8, 'q': [-152, 1]},
                                {'m': -6, 'q': [2907, 1]},
                                {'m': -4, 'q': [-15504, 1]},
                                {'m': -2, 'q': [25194, 1]},
                                {'m': 2, 'q': [-25194, 1]},
                                {'m': 4, 'q': [15504, 1]},
                                {'m': 6, 'q': [-2907, 1]},
                                {'m': 8, 'q': [152, 1]},
                                {'m': 10, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tg', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': -7, 'q': [1, 1]}, {'m': 7, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-7,1), 'm': -9},
                                {'e': Rational(-161,1), 'm': -7},
                                {'e': Rational(-476,1), 'm': -5},
                                {'e': Rational(748,1), 'm': -3},
                                {'e': Rational(1326,1), 'm': -1},
                                {'e': Rational(-1326,1), 'm': 1},
                                {'e': Rational(-748,1), 'm': 3},
                                {'e': Rational(476,1), 'm': 5},
                                {'e': Rational(161,1), 'm': 7},
                                {'e': Rational(7,1), 'm': 9}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -10, 'q': [1, 1]},
                                {'m': -8, 'q': [-88, 1]},
                                {'m': -6, 'q': [731, 1]},
                                {'m': -4, 'q': [-272, 1]},
                                {'m': -2, 'q': [-3094, 1]},
                                {'m': 2, 'q': [3094, 1]},
                                {'m': 4, 'q': [272, 1]},
                                {'m': 6, 'q': [-731, 1]},
                                {'m': 8, 'q': [88, 1]},
                                {'m': 10, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tg', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': -5, 'q': [1, 1]}, {'m': 5, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(5,1), 'm': -9},
                                {'e': Rational(35,1), 'm': -7},
                                {'e': Rational(-124,1), 'm': -5},
                                {'e': Rational(-20,1), 'm': -3},
                                {'e': Rational(390,1), 'm': -1},
                                {'e': Rational(-390,1), 'm': 1},
                                {'e': Rational(20,1), 'm': 3},
                                {'e': Rational(124,1), 'm': 5},
                                {'e': Rational(-35,1), 'm': 7},
                                {'e': Rational(-5,1), 'm': 9}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -10, 'q': [1, 1]},
                                {'m': -8, 'q': [-40, 1]},
                                {'m': -6, 'q': [-5, 1]},
                                {'m': -4, 'q': [400, 1]},
                                {'m': -2, 'q': [650, 1]},
                                {'m': 2, 'q': [-650, 1]},
                                {'m': 4, 'q': [-400, 1]},
                                {'m': 6, 'q': [5, 1]},
                                {'m': 8, 'q': [40, 1]},
                                {'m': 10, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tg', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'m': -3, 'q': [1, 1]}, {'m': 3, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-3,1), 'm': -9},
                                {'e': Rational(11,1), 'm': -7},
                                {'e': Rational(4,1), 'm': -5},
                                {'e': Rational(-84,1), 'm': -3},
                                {'e': Rational(182,1), 'm': -1},
                                {'e': Rational(-182,1), 'm': 1},
                                {'e': Rational(84,1), 'm': 3},
                                {'e': Rational(-4,1), 'm': 5},
                                {'e': Rational(-11,1), 'm': 7},
                                {'e': Rational(3,1), 'm': 9}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -10, 'q': [1, 1]},
                                {'m': -8, 'q': [-8, 1]},
                                {'m': -6, 'q': [-69, 1]},
                                {'m': -4, 'q': [-176, 1]},
                                {'m': -2, 'q': [-182, 1]},
                                {'m': 2, 'q': [182, 1]},
                                {'m': 4, 'q': [176, 1]},
                                {'m': 6, 'q': [69, 1]},
                                {'m': 8, 'q': [8, 1]},
                                {'m': 10, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'Tg', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'m': -1, 'q': [1, 1]}, {'m': 1, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -9},
                                {'e': Rational(-9,1), 'm': -7},
                                {'e': Rational(36,1), 'm': -5},
                                {'e': Rational(-84,1), 'm': -3},
                                {'e': Rational(126,1), 'm': -1},
                                {'e': Rational(-126,1), 'm': 1},
                                {'e': Rational(84,1), 'm': 3},
                                {'e': Rational(-36,1), 'm': 5},
                                {'e': Rational(9,1), 'm': 7},
                                {'e': Rational(-1,1), 'm': 9}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -10, 'q': [1, 1]},
                                {'m': -8, 'q': [8, 1]},
                                {'m': -6, 'q': [27, 1]},
                                {'m': -4, 'q': [48, 1]},
                                {'m': -2, 'q': [42, 1]},
                                {'m': 2, 'q': [-42, 1]},
                                {'m': 4, 'q': [-48, 1]},
                                {'m': 6, 'q': [-27, 1]},
                                {'m': 8, 'q': [-8, 1]},
                                {'m': 10, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                }
            ],
            'vector_count': 121
        },
        'from': 'rotation/Th#/subduction_basis',
        'full_set': 'rotation/Th#/subduction_basis/full_set',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {'1E': 0, 'A': 1, 'T': 0},
            {'1E': 0, 'A': 0, 'T': 1},
            {'1E': 1, 'A': 0, 'T': 1},
            {'1E': 0, 'A': 1, 'T': 2},
            {'1E': 1, 'A': 1, 'T': 2},
            {'1E': 1, 'A': 0, 'T': 3},
            {'1E': 1, 'A': 2, 'T': 3}
        ],
        'u': [
            {'1E': 0, 'A': 1, 'T': 0},
            {'1E': 0, 'A': 0, 'T': 1},
            {'1E': 1, 'A': 0, 'T': 1},
            {'1E': 0, 'A': 1, 'T': 2},
            {'1E': 1, 'A': 1, 'T': 2},
            {'1E': 1, 'A': 0, 'T': 3},
            {'1E': 1, 'A': 2, 'T': 3}
        ]
    },
    'subduction_o3': 'rotation/T#/subduction_o3',
    'subgroup_lattice': {
        'lattice': 'rotation/Th#/subgroup_lattice',
        'nodes': [
            {'magnetic_type': 'I', 'node': 'n00', 'record': 'rotation/C1#', 'symbol': 'C_1'},
            {'magnetic_type': 'I', 'node': 'n01', 'record': 'rotation/C2#', 'symbol': 'C_2'},
            {
                'magnetic_type': 'III',
                'node': 'n02',
                'record': 'magnetic/S2-C1#',
                'symbol': 'S_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n03',
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {'magnetic_type': 'I', 'node': 'n04', 'record': 'rotation/C3#', 'symbol': 'C_3'},
            {'magnetic_type': 'I', 'node': 'n05', 'record': 'rotation/D2#', 'symbol': 'D_2'},
            {
                'magnetic_type': 'III',
                'node': 'n06',
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n07',
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n08',
                'record': 'magnetic/S6-C3#',
                'symbol': 'S_6(C_3)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n09',
                'record': 'magnetic/D2h-D2#',
                'symbol': 'D_2h(D_2)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {'magnetic_type': 'I', 'node': 'n10', 'record': 'rotation/T#', 'symbol': 'T'},
            {
                'magnetic_type': 'III',
                'node': 'n11',
                'record': 'magnetic/Th-T#',
                'symbol': 'T_h(T)',
                'unitary': {'member': 0, 'node': 'n10'}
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
            'symmetrized_cube': [
                {'corepresentation': 'A', 'multiplicity': 2},
                {'corepresentation': '1E', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'T', 'multiplicity': 1}],
            'corepresentation': 'T',
            'symmetrized_cube': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': 'T', 'multiplicity': 3}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E', 'multiplicity': 1},
                {'corepresentation': 'T', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/T#/character_table/irreps',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 4, '3,1': 3},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 4, '3,1': 3},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 0, '2,1': 0, '2,2': 4, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 1, '2,2': 4, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A',
            'series': {
                'axial_even': {'denominator': [2, 3, 4], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 3, 4], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 1, '1,3': 9, '2,1': 1, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 1, '1,3': 9, '2,1': 1, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 3, '2,1': 1, '2,2': 12, '3,1': 3},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 3, '2,1': 3, '2,2': 12, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1, 0, 2, 1, 2, 0, 1, 0, 0, 1]},
                'polar_even': {'denominator': [2, 4, 6], 'numerator': [1, 0, 2, 1, 2, 0, 1, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 5, '1,2': 5, '1,3': 16, '2,1': 5, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 5, '1,3': 16, '2,1': 5, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 8, '1,3': 7, '2,1': 5, '2,2': 20, '3,1': 7},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 7, '2,1': 8, '2,2': 20, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'T',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 1, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 1, 1]},
                'polar_odd': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 5, '1,2': 5, '1,3': 16, '2,1': 5, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 5, '1,3': 16, '2,1': 5, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 8, '1,3': 7, '2,1': 5, '2,2': 20, '3,1': 7},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 7, '2,1': 8, '2,2': 20, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 1, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 1, 1]},
                'polar_odd': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 12, '1,2': 16, '1,3': 39, '2,1': 16, '2,2': 48, '3,1': 39},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 16, '1,3': 39, '2,1': 16, '2,2': 48, '3,1': 39},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 21, '1,3': 24, '2,1': 16, '2,2': 48, '3,1': 24},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 16, '1,3': 24, '2,1': 21, '2,2': 48, '3,1': 24},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [2, 1, 2]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [2, 3, 5, 4, 5, 2, 3, 1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [2, 3, 5, 4, 5, 2, 3, 1]},
                'polar_odd': {'denominator': [1, 2, 2], 'numerator': [2, 1, 2]}
            }
        }
    ]
}
