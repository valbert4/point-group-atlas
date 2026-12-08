# S2-C1 (S_2(C_1)): data/json/S2-C1.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['A'],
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
                        'pointer': 'rotation/C1#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {'characters': [[Rational(1,1)]], 'classes': [['E']], 'rows': [['A']]},
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A'
        }
    ],
    'frame': {
        'matrix': [
            [Rational(1,1), Rational(0,1), Rational(0,1)],
            [Rational(0,1), Rational(1,1), Rational(0,1)],
            [Rational(0,1), Rational(0,1), Rational(1,1)]
        ],
        'node': 'n00'
    },
    'fusion': {
        'corepresentations': ['A'],
        'products': [{'a': 'A', 'b': 'A', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]}]
    },
    'group': {
        'G': 'rotation/S2#',
        'H': 'rotation/C1#',
        'abstract_type': 'rotation/S2#/group/abstract_type',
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
        'centralizer': {'normalizer_index': 1, 'symbol': "O(3)1'"},
        'gap_smallgroup_id': 'rotation/S2#/group/gap_smallgroup_id',
        'hermann_mauguin': "-1'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/C1#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/S2#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/S2#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/C1#'
            }
        },
        'magnetic_type': 'III',
        'node': 'n00',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "O(3)1'"},
        'preimage': 'magnetic-double/2S2-C1#',
        'symbol': 'S_2(C_1)',
        'symmetry_number': 'rotation/S2#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/S2#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '1'}], 'degree': 1}],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/g/table/0/Ag'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/u/table/1/Ag'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/g/table/2/Ag'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/u/table/3/Ag'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/g/table/4/Ag'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/u/table/0/Ag'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/g/table/1/Ag'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/u/table/2/Ag'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/g/table/3/Ag'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/u/table/4/Ag'
            },
            {
                'J': 0,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/g/table/0/Au'
            },
            {
                'J': 1,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/u/table/1/Au'
            },
            {
                'J': 2,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/g/table/2/Au'
            },
            {
                'J': 3,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/u/table/3/Au'
            },
            {
                'J': 4,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/g/table/4/Au'
            },
            {
                'J': 0,
                'kind': 'magnetic',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/u/table/0/Au'
            },
            {
                'J': 1,
                'kind': 'magnetic',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/g/table/1/Au'
            },
            {
                'J': 2,
                'kind': 'magnetic',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/u/table/2/Au'
            },
            {
                'J': 3,
                'kind': 'magnetic',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/g/table/3/Au'
            },
            {
                'J': 4,
                'kind': 'magnetic',
                'multiplicity': 'rotation/S2#/subduction_o3/parities/u/table/4/Au'
            }
        ],
        'rings': {
            'axial_even': 'rotation/C1#/invariants',
            'axial_odd': 'rotation/S2#/invariants',
            'polar_even': 'rotation/S2#/invariants',
            'polar_odd': 'rotation/C1#/invariants'
        },
        'two_vectors': {
            'counts': 'rotation/S2#/invariants/vector_pairs/0/counts',
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': 'rotation/S2#/invariants/vector_pairs/0/polynomials'
        },
        'vector_pairs': [
            {
                'counts': 'rotation/S2#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/S2#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/S2#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': 'rotation/S2#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/S2#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/S2#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/S2#/invariants/vector_pairs/2/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/S2#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': 'rotation/S2#/invariants/vector_pairs/2/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/S2#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 18},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 45},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 36},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 90},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 60},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 90},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    'rotation/S2#/invariants/vector_pairs/2/polynomials/1',
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/S2#/invariants/vector_pairs/1/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/S2#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/S2#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 18},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 45},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 36},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 90},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 60},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 90},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['axial_even', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    'rotation/S2#/invariants/vector_pairs/2/polynomials/1',
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/S2#/invariants/vector_pairs/2/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/S2#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/S2#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/S2-C1.json.gz',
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
                    'electric': {'count': [1, 0, 5, 0, 9]},
                    'electric-toroidal': {'count': [0, 3, 0, 7, 0]},
                    'magnetic': {'count': [1, 0, 5, 0, 9]},
                    'magnetic-toroidal': {'count': [0, 3, 0, 7, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 0, 3]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 3, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [1, 0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 3, 0, 1]}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'terms': [{'irrep': 'Ag', 'multiplicity': 6}, {'irrep': 'Au', 'multiplicity': 3}]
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
                    'electric': {'count': [6, 9, 30, 21, 54]},
                    'electric-toroidal': {'count': [3, 18, 15, 42, 27]},
                    'magnetic': {'count': [6, 9, 30, 21, 54]},
                    'magnetic-toroidal': {'count': [3, 18, 15, 42, 27]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [6, 9, 18, 3]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [3, 18, 9, 6]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [6, 9, 18, 3]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [3, 18, 9, 6]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'terms': [{'irrep': 'Ag', 'multiplicity': 15}, {'irrep': 'Au', 'multiplicity': 10}]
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
                    'electric': {'count': [15, 30, 75, 70, 135]},
                    'electric-toroidal': {'count': [10, 45, 50, 105, 90]},
                    'magnetic': {'count': [15, 30, 75, 70, 135]},
                    'magnetic-toroidal': {'count': [10, 45, 50, 105, 90]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [15, 30, 45, 10]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [10, 45, 30, 15]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [15, 30, 45, 10]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [10, 45, 30, 15]}
                }
            }
        ]
    },
    'level_operators': [],
    'orbifold': {
        'G': 'rotation/S2#/orbifold',
        'H': 'rotation/C1#/orbifold',
        'images': {
            'axial_even': 'rotation/C1#/orbifold',
            'axial_odd': 'rotation/S2#/orbifold',
            'polar_even': 'rotation/S2#/orbifold',
            'polar_odd': 'rotation/C1#/orbifold'
        }
    },
    'permutation_representations': 'rotation/S2#/permutation_representations',
    'representative': 1,
    'schema': 'point-group-atlas/magnetic/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'i', 'elements': [1], 'sign': -1}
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
                    'corepresentation': 'A',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'Au',
            'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'J_max': 10,
            'J_min': 0,
            'block_count': 121,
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
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 1,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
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
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(-1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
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
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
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
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(-1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 6},
                    'kappa': 6,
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
                    'from': {'irrep': 'Au', 'kappa': 7},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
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
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [1, 1]}],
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
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(-1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 6},
                    'kappa': 6,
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
                    'from': {'irrep': 'Ag', 'kappa': 7},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(-1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 8},
                    'kappa': 8,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 9},
                    'kappa': 9,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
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
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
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
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(-1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 6},
                    'kappa': 6,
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
                    'from': {'irrep': 'Au', 'kappa': 7},
                    'kappa': 7,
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
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 8},
                    'kappa': 8,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 9},
                    'kappa': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 10},
                    'kappa': 10,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(1,1), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 11},
                    'kappa': 11,
                    'vectors': [
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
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
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [1, 1]}],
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
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(-1,1), 'm': -1}],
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
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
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
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 6},
                    'kappa': 6,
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
                    'from': {'irrep': 'Ag', 'kappa': 7},
                    'kappa': 7,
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
                    'from': {'irrep': 'Ag', 'kappa': 8},
                    'kappa': 8,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 9},
                    'kappa': 9,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 10},
                    'kappa': 10,
                    'vectors': [
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 11},
                    'kappa': 11,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(-1,1), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 12},
                    'kappa': 12,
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
                    'from': {'irrep': 'Ag', 'kappa': 13},
                    'kappa': 13,
                    'vectors': [
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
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
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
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
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [-1, 1]}],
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
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [1, 1]}],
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
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(-1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 6},
                    'kappa': 6,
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
                    'from': {'irrep': 'Au', 'kappa': 7},
                    'kappa': 7,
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
                    'from': {'irrep': 'Au', 'kappa': 8},
                    'kappa': 8,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 9},
                    'kappa': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 10},
                    'kappa': 10,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(1,1), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 11},
                    'kappa': 11,
                    'vectors': [
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 12},
                    'kappa': 12,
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
                    'from': {'irrep': 'Au', 'kappa': 13},
                    'kappa': 13,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(-1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 14},
                    'kappa': 14,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 7}, {'e': Rational(1,1), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 15},
                    'kappa': 15,
                    'vectors': [
                        {
                            'components': [{'m': 7, 'q': [1, 1]}, {'m': -7, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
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
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [1, 1]}],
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
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(-1,1), 'm': -1}],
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
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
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
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 6},
                    'kappa': 6,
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
                    'from': {'irrep': 'Ag', 'kappa': 7},
                    'kappa': 7,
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
                    'from': {'irrep': 'Ag', 'kappa': 8},
                    'kappa': 8,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 9},
                    'kappa': 9,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 10},
                    'kappa': 10,
                    'vectors': [
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 11},
                    'kappa': 11,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(-1,1), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 12},
                    'kappa': 12,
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
                    'from': {'irrep': 'Ag', 'kappa': 13},
                    'kappa': 13,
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
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 14},
                    'kappa': 14,
                    'vectors': [
                        {
                            'components': [{'m': 7, 'q': [1, 1]}, {'m': -7, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 15},
                    'kappa': 15,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 7}, {'e': Rational(-1,1), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 16},
                    'kappa': 16,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 17},
                    'kappa': 17,
                    'vectors': [
                        {
                            'components': [{'m': 8, 'q': [1, 1]}, {'m': -8, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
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
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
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
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [-1, 1]}],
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
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [1, 1]}],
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
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(-1,1), 'm': -2}],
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
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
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
                    'from': {'irrep': 'Au', 'kappa': 8},
                    'kappa': 8,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 9},
                    'kappa': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 10},
                    'kappa': 10,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(1,1), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 11},
                    'kappa': 11,
                    'vectors': [
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 12},
                    'kappa': 12,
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
                    'from': {'irrep': 'Au', 'kappa': 13},
                    'kappa': 13,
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
                    'from': {'irrep': 'Au', 'kappa': 14},
                    'kappa': 14,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 7}, {'e': Rational(1,1), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 15},
                    'kappa': 15,
                    'vectors': [
                        {
                            'components': [{'m': 7, 'q': [1, 1]}, {'m': -7, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 16},
                    'kappa': 16,
                    'vectors': [
                        {
                            'components': [{'m': 8, 'q': [1, 1]}, {'m': -8, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 17},
                    'kappa': 17,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(-1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 18},
                    'kappa': 18,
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
                    'from': {'irrep': 'Au', 'kappa': 19},
                    'kappa': 19,
                    'vectors': [
                        {
                            'components': [{'m': 9, 'q': [1, 1]}, {'m': -9, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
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
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [1, 1]}],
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
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(-1,1), 'm': -1}],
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
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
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
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [-1, 1]}],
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
                    'from': {'irrep': 'Ag', 'kappa': 7},
                    'kappa': 7,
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
                    'from': {'irrep': 'Ag', 'kappa': 8},
                    'kappa': 8,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 9},
                    'kappa': 9,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 10},
                    'kappa': 10,
                    'vectors': [
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 11},
                    'kappa': 11,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(-1,1), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 12},
                    'kappa': 12,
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
                    'from': {'irrep': 'Ag', 'kappa': 13},
                    'kappa': 13,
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
                    'from': {'irrep': 'Ag', 'kappa': 14},
                    'kappa': 14,
                    'vectors': [
                        {
                            'components': [{'m': 7, 'q': [1, 1]}, {'m': -7, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 15},
                    'kappa': 15,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 7}, {'e': Rational(-1,1), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 16},
                    'kappa': 16,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 17},
                    'kappa': 17,
                    'vectors': [
                        {
                            'components': [{'m': 8, 'q': [1, 1]}, {'m': -8, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 18},
                    'kappa': 18,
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
                    'from': {'irrep': 'Ag', 'kappa': 19},
                    'kappa': 19,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 9}, {'e': Rational(-1,1), 'm': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 20},
                    'kappa': 20,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 10}, {'e': Rational(1,1), 'm': -10}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 21},
                    'kappa': 21,
                    'vectors': [
                        {
                            'components': [{'m': 10, 'q': [1, 1]}, {'m': -10, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                }
            ],
            'vector_count': 121
        },
        'from': 'rotation/S2#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [{'A': 1}, {'A': 3}, {'A': 5}, {'A': 7}, {'A': 9}, {'A': 11}, {'A': 13}],
        'u': [{'A': 1}, {'A': 3}, {'A': 5}, {'A': 7}, {'A': 9}, {'A': 11}, {'A': 13}]
    },
    'subduction_o3': 'rotation/C1#/subduction_o3',
    'subgroup_lattice': {
        'lattice': 'rotation/S2#/subgroup_lattice',
        'nodes': [
            {'magnetic_type': 'I', 'node': 'n00', 'record': 'rotation/C1#', 'symbol': 'C_1'},
            {
                'magnetic_type': 'III',
                'node': 'n01',
                'record': 'magnetic/S2-C1#',
                'symbol': 'S_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A',
            'symmetrized_cube': [{'corepresentation': 'A', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'rotation/C1#/character_table/irreps',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 9, '1,2': 0, '1,3': 30, '2,1': 0, '2,2': 36, '3,1': 30},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 9, '1,2': 0, '1,3': 30, '2,1': 0, '2,2': 36, '3,1': 30},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 18, '1,3': 0, '2,1': 0, '2,2': 36, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 18, '2,2': 36, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A',
            'series': {
                'axial_even': {'denominator': [1, 1, 1], 'numerator': [1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 0, 3]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 3]},
                'polar_odd': {'denominator': [1, 1, 1], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 54, '1,2': 54, '1,3': 180, '2,1': 54, '2,2': 216, '3,1': 180},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 54, '1,2': 54, '1,3': 180, '2,1': 54, '2,2': 216, '3,1': 180},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 27, '1,2': 108, '1,3': 90, '2,1': 54, '2,2': 216, '3,1': 90},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 27, '1,2': 54, '1,3': 90, '2,1': 108, '2,2': 216, '3,1': 90},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [1, 1, 1], 'numerator': [6]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [6, 9, 18, 3]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [6, 9, 18, 3]},
                'polar_odd': {'denominator': [1, 1, 1], 'numerator': [6]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 135, '1,2': 180, '1,3': 450, '2,1': 180, '2,2': 540, '3,1': 450},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 135, '1,2': 180, '1,3': 450, '2,1': 180, '2,2': 540, '3,1': 450},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 90, '1,2': 270, '1,3': 300, '2,1': 180, '2,2': 540, '3,1': 300},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 90, '1,2': 180, '1,3': 300, '2,1': 270, '2,2': 540, '3,1': 300},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [1, 1, 1], 'numerator': [15]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [15, 30, 45, 10]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [15, 30, 45, 10]},
                'polar_odd': {'denominator': [1, 1, 1], 'numerator': [15]}
            }
        }
    ]
}
