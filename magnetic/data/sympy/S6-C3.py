# S6-C3 (S_6(C_3)): data/json/S6-C3.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['A', '1E1'],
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
                        'pointer': 'rotation/C3#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E1',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C3#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E1',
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
                        'c': '1E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [[Rational(1,1), Rational(1,1)], [Rational(2,1), Rational(-1,1)]],
        'classes': [['E'], ['C3', 'C32']],
        'rows': [['A'], ['1E1', '2E1']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A'
        },
        {'case': 'c', 'indicator': 0, 'irrep': '1E1', 'partner': '2E1'}
    ],
    'frame': {
        'matrix': [
            [Rational(1,1), Rational(0,1), Rational(0,1)],
            [Rational(0,1), Rational(1,1), Rational(0,1)],
            [Rational(0,1), Rational(0,1), Rational(1,1)]
        ],
        'node': 'n02'
    },
    'fusion': {
        'corepresentations': ['A', '1E1'],
        'products': [
            {'a': 'A', 'b': 'A', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E1', 'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]},
            {
                'a': '1E1',
                'b': '1E1',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 2},
                    {'corepresentation': '1E1', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/S6#',
        'H': 'rotation/C3#',
        'abstract_type': 'rotation/S6#/group/abstract_type',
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
        'gap_smallgroup_id': 'rotation/S6#/group/gap_smallgroup_id',
        'hermann_mauguin': "-3'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/C3#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/S6#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/S6#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/C3#'
            }
        },
        'magnetic_type': 'III',
        'node': 'n02',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "D_infh1'"},
        'preimage': 'magnetic-double/2S6-C3#',
        'symbol': 'S_6(C_3)',
        'symmetry_number': 'rotation/S6#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/S6#/subduction_basis',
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
                'corepresentation': '1E1',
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
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/g/table/0/Ag'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/u/table/1/Ag'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/g/table/2/Ag'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/u/table/3/Ag'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/g/table/4/Ag'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/u/table/0/Ag'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/g/table/1/Ag'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/u/table/2/Ag'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/g/table/3/Ag'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/u/table/4/Ag'
            },
            {
                'J': 0,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/g/table/0/Au'
            },
            {
                'J': 1,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/u/table/1/Au'
            },
            {
                'J': 2,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/g/table/2/Au'
            },
            {
                'J': 3,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/u/table/3/Au'
            },
            {
                'J': 4,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/g/table/4/Au'
            },
            {
                'J': 0,
                'kind': 'magnetic',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/u/table/0/Au'
            },
            {
                'J': 1,
                'kind': 'magnetic',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/g/table/1/Au'
            },
            {
                'J': 2,
                'kind': 'magnetic',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/u/table/2/Au'
            },
            {
                'J': 3,
                'kind': 'magnetic',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/g/table/3/Au'
            },
            {
                'J': 4,
                'kind': 'magnetic',
                'multiplicity': 'rotation/S6#/subduction_o3/parities/u/table/4/Au'
            }
        ],
        'rings': {
            'axial_even': 'rotation/C3#/invariants',
            'axial_odd': 'rotation/S6#/invariants',
            'polar_even': 'rotation/S6#/invariants',
            'polar_odd': 'rotation/C3#/invariants'
        },
        'two_vectors': {
            'counts': 'rotation/S6#/invariants/vector_pairs/0/counts',
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': 'rotation/S6#/invariants/vector_pairs/0/polynomials'
        },
        'vector_pairs': [
            {
                'counts': 'rotation/S6#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/S6#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/S6#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': 'rotation/S6#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/S6#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/S6#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/S6#/invariants/vector_pairs/2/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/S6#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': 'rotation/S6#/invariants/vector_pairs/2/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/S6#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 6},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 15},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 12},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 30},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 20},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 30},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    'rotation/S6#/invariants/vector_pairs/2/polynomials/1',
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/S6#/invariants/vector_pairs/1/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/S6#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/S6#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 6},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 15},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 12},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 30},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 20},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 30},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['axial_even', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    'rotation/S6#/invariants/vector_pairs/2/polynomials/1',
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/S6#/invariants/vector_pairs/2/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/S6#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/S6#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/S6-C3.json.gz',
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
                    'electric': {'count': [1, 0, 1, 0, 3]},
                    'electric-toroidal': {'count': [0, 1, 0, 3, 0]},
                    'magnetic': {'count': [1, 0, 1, 0, 3]},
                    'magnetic-toroidal': {'count': [0, 1, 0, 3, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 0, 0, 2, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 1, 0, 2, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [1, 0, 0, 0, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 1, 0, 2, 0, 0, 0, 1]}
                }
            },
            {
                'blocks': ['1E1', '2E1'],
                'case': 'c',
                'dimension': 2,
                'kramers': False,
                'level': '1E1',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 1},
                        {'irrep': '1E1g', 'multiplicity': 1},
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
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 5, 3, 9]},
                    'electric-toroidal': {'count': [1, 3, 1, 7, 3]},
                    'magnetic': {'count': [1, 1, 5, 3, 9]},
                    'magnetic-toroidal': {'count': [1, 3, 1, 7, 3]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 1, 4, 2, 4, 0, 3, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [1, 3, 0, 4, 2, 4, 1, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [1, 1, 4, 2, 4, 0, 3, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [1, 3, 0, 4, 2, 4, 1, 1]}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 2},
                        {'irrep': '1E1g', 'multiplicity': 2},
                        {'irrep': 'Au', 'multiplicity': 1},
                        {'irrep': '1E1u', 'multiplicity': 1}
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
                    'electric': {'count': [2, 3, 10, 7, 18]},
                    'electric-toroidal': {'count': [1, 6, 5, 14, 9]},
                    'magnetic': {'count': [2, 3, 10, 7, 18]},
                    'magnetic-toroidal': {'count': [1, 6, 5, 14, 9]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [2, 3, 6, 1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [1, 6, 3, 2]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [2, 3, 6, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [1, 6, 3, 2]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 5},
                        {'irrep': '1E1g', 'multiplicity': 5},
                        {'irrep': 'Au', 'multiplicity': 4},
                        {'irrep': '1E1u', 'multiplicity': 3}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 10,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [5, 10, 25, 24, 45]},
                    'electric-toroidal': {'count': [4, 15, 16, 35, 30]},
                    'magnetic': {'count': [5, 10, 25, 24, 45]},
                    'magnetic-toroidal': {'count': [4, 15, 16, 35, 30]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [5, 10, 20, 14, 20, 12, 15, 4]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [4, 15, 12, 20, 14, 20, 10, 5]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [5, 10, 20, 14, 20, 12, 15, 4]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [4, 15, 12, 20, 14, 20, 10, 5]}
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': '1E1',
            'terms': [
                {'irrep': 'Ag', 'multiplicity': 1},
                {'irrep': '1E1g', 'multiplicity': 1},
                {'irrep': 'Au', 'multiplicity': 1}
            ]
        }
    ],
    'orbifold': {
        'G': 'rotation/S6#/orbifold',
        'H': 'rotation/C3#/orbifold',
        'images': {
            'axial_even': 'rotation/C3#/orbifold',
            'axial_odd': 'rotation/S6#/orbifold',
            'polar_even': 'rotation/S6#/orbifold',
            'polar_odd': 'rotation/C3#/orbifold'
        }
    },
    'permutation_representations': 'rotation/S6#/permutation_representations',
    'representative': 3,
    'schema': 'point-group-atlas/magnetic/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'C3', 'elements': [1], 'sign': 1},
        {'class': 'C32', 'elements': [2], 'sign': 1},
        {'class': 'i', 'elements': [3], 'sign': -1},
        {'class': 'S6', 'elements': [4], 'sign': -1},
        {'class': 'S65', 'elements': [5], 'sign': -1}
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
                    'corepresentation': '1E1',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E1g',
            'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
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
                    'corepresentation': '1E1',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2}]}
                    ]
                }
            ],
            'irrep': '1E1u',
            'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'J_max': 10,
            'J_min': 0,
            'block_count': 81,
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
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 1},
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
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 2}
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 2}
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
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 2}
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 2}], 'mu': 2}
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
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(-1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 2}
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 2}
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 2}
                    ]
                },
                {
                    'J': 5,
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
                    'J': 5,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 2}
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 2}], 'mu': 2}
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': -4}], 'mu': 2}
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 2}
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(-1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 2}
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 2}
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 2}
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 5}], 'mu': 2}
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(-1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 2}
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 2}], 'mu': 2}
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': -4}], 'mu': 2}
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 2}
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 7}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -7}], 'mu': 2}
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(-1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 2}
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 2}
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 2}
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 5}], 'mu': 2}
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 7}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': -7}], 'mu': 2}
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 6},
                    'kappa': 6,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -8}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 8}], 'mu': 2}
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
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
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(-1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 6},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 9}, {'e': Rational(1,1), 'm': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 7},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'m': 9, 'q': [1, 1]}, {'m': -9, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 2}
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 2}], 'mu': 2}
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': -4}], 'mu': 2}
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 2}
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 7}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -7}], 'mu': 2}
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1u', 'kappa': 6},
                    'kappa': 6,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -8}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 8}], 'mu': 2}
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(-1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 6},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [{'m': 9, 'q': [1, 1]}, {'m': -9, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 7},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 9}, {'e': Rational(-1,1), 'm': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 2}
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 2}
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 2}
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 5}], 'mu': 2}
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 7}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': -7}], 'mu': 2}
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 6},
                    'kappa': 6,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -8}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 8}], 'mu': 2}
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E1',
                    'dim': 2,
                    'from': {'irrep': '1E1g', 'kappa': 7},
                    'kappa': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 10}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -10}], 'mu': 2}
                    ]
                }
            ],
            'vector_count': 121
        },
        'from': 'rotation/S6#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {'1E1': 0, 'A': 1},
            {'1E1': 1, 'A': 1},
            {'1E1': 2, 'A': 1},
            {'1E1': 2, 'A': 3},
            {'1E1': 3, 'A': 3},
            {'1E1': 4, 'A': 3},
            {'1E1': 4, 'A': 5}
        ],
        'u': [
            {'1E1': 0, 'A': 1},
            {'1E1': 1, 'A': 1},
            {'1E1': 2, 'A': 1},
            {'1E1': 2, 'A': 3},
            {'1E1': 3, 'A': 3},
            {'1E1': 4, 'A': 3},
            {'1E1': 4, 'A': 5}
        ]
    },
    'subduction_o3': 'rotation/C3#/subduction_o3',
    'subgroup_lattice': {
        'lattice': 'rotation/S6#/subgroup_lattice',
        'nodes': [
            {'magnetic_type': 'I', 'node': 'n00', 'record': 'rotation/C1#', 'symbol': 'C_1'},
            {
                'magnetic_type': 'III',
                'node': 'n01',
                'record': 'magnetic/S2-C1#',
                'symbol': 'S_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {'magnetic_type': 'I', 'node': 'n02', 'record': 'rotation/C3#', 'symbol': 'C_3'},
            {
                'magnetic_type': 'III',
                'node': 'n03',
                'record': 'magnetic/S6-C3#',
                'symbol': 'S_6(C_3)',
                'unitary': {'member': 0, 'node': 'n02'}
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
            'corepresentation': '1E1',
            'symmetrized_cube': [
                {'corepresentation': 'A', 'multiplicity': 2},
                {'corepresentation': '1E1', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E1', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/C3#/character_table/irreps',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 10, '2,1': 0, '2,2': 12, '3,1': 10},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 10, '2,1': 0, '2,2': 12, '3,1': 10},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 6, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 6, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A',
            'series': {
                'axial_even': {'denominator': [1, 2, 3], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 2, 0, 1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 2, 0, 1]},
                'polar_odd': {'denominator': [1, 2, 3], 'numerator': [1, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 9, '1,2': 6, '1,3': 30, '2,1': 6, '2,2': 36, '3,1': 30},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 9, '1,2': 6, '1,3': 30, '2,1': 6, '2,2': 36, '3,1': 30},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 18, '1,3': 10, '2,1': 6, '2,2': 36, '3,1': 10},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 6, '1,3': 10, '2,1': 18, '2,2': 36, '3,1': 10},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1',
            'series': {
                'axial_even': {'denominator': [1, 1, 1], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [1, 1, 4, 2, 4, 0, 3, 1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 1, 4, 2, 4, 0, 3, 1]},
                'polar_odd': {'denominator': [1, 1, 1], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 18, '1,2': 18, '1,3': 60, '2,1': 18, '2,2': 72, '3,1': 60},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 18, '1,2': 18, '1,3': 60, '2,1': 18, '2,2': 72, '3,1': 60},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 9, '1,2': 36, '1,3': 30, '2,1': 18, '2,2': 72, '3,1': 30},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 9, '1,2': 18, '1,3': 30, '2,1': 36, '2,2': 72, '3,1': 30},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [1, 1, 1], 'numerator': [2]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [2, 3, 6, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [2, 3, 6, 1]},
                'polar_odd': {'denominator': [1, 1, 1], 'numerator': [2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 45, '1,2': 60, '1,3': 150, '2,1': 60, '2,2': 180, '3,1': 150},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 45, '1,2': 60, '1,3': 150, '2,1': 60, '2,2': 180, '3,1': 150},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 30, '1,2': 90, '1,3': 100, '2,1': 60, '2,2': 180, '3,1': 100},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 30, '1,2': 60, '1,3': 100, '2,1': 90, '2,2': 180, '3,1': 100},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [1, 1, 1], 'numerator': [5]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [5, 10, 20, 14, 20, 12, 15, 4]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [5, 10, 20, 14, 20, 12, 15, 4]},
                'polar_odd': {'denominator': [1, 1, 1], 'numerator': [5]}
            }
        }
    ]
}
