# D1h-1p (D_1h1'): data/json/D1h-1p.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['A1p', 'A2p', 'A1pp', 'A2pp'],
        'kind': 'table',
        'products': [
            {
                'a': 'A1p',
                'b': 'A1p',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D1h#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'A2p',
                'couplings': [
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D1h#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'A1pp',
                'couplings': [
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D1h#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'A2pp',
                'couplings': [
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D1h#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'A2p',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D1h#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'A1pp',
                'couplings': [
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D1h#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'A2pp',
                'couplings': [
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D1h#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'A1pp',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D1h#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'A2pp',
                'couplings': [
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D1h#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'A2pp',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D1h#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [
            [Rational(1,1), Rational(1,1), Rational(1,1), Rational(1,1)],
            [Rational(1,1), Rational(-1,1), Rational(1,1), Rational(-1,1)],
            [Rational(1,1), Rational(1,1), Rational(-1,1), Rational(-1,1)],
            [Rational(1,1), Rational(-1,1), Rational(-1,1), Rational(1,1)]
        ],
        'classes': [['E'], ['C2'], ['sh'], ['sv']],
        'rows': [['A1p'], ['A2p'], ['A1pp'], ['A2pp']]
    },
    'corepresentations': [
        {
            'N': 'rotation/D1h#/clebsch_gordan/products/0/couplings/0',
            'case': 'a',
            'irrep': 'A1p'
        },
        {
            'N': 'rotation/D1h#/clebsch_gordan/products/4/couplings/0',
            'case': 'a',
            'irrep': 'A2p'
        },
        {
            'N': 'rotation/D1h#/clebsch_gordan/products/7/couplings/0',
            'case': 'a',
            'irrep': 'A1pp'
        },
        {
            'N': 'rotation/D1h#/clebsch_gordan/products/9/couplings/0',
            'case': 'a',
            'irrep': 'A2pp'
        }
    ],
    'fusion': {
        'corepresentations': ['A1p', 'A2p', 'A1pp', 'A2pp'],
        'products': [
            {'a': 'A1p', 'b': 'A1p', 'terms': [{'corepresentation': 'A1p', 'multiplicity': 1}]},
            {'a': 'A1p', 'b': 'A2p', 'terms': [{'corepresentation': 'A2p', 'multiplicity': 1}]},
            {
                'a': 'A1p',
                'b': 'A1pp',
                'terms': [{'corepresentation': 'A1pp', 'multiplicity': 1}]
            },
            {
                'a': 'A1p',
                'b': 'A2pp',
                'terms': [{'corepresentation': 'A2pp', 'multiplicity': 1}]
            },
            {'a': 'A2p', 'b': 'A2p', 'terms': [{'corepresentation': 'A1p', 'multiplicity': 1}]},
            {
                'a': 'A2p',
                'b': 'A1pp',
                'terms': [{'corepresentation': 'A2pp', 'multiplicity': 1}]
            },
            {
                'a': 'A2p',
                'b': 'A2pp',
                'terms': [{'corepresentation': 'A1pp', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'A1pp',
                'terms': [{'corepresentation': 'A1p', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'A2pp',
                'terms': [{'corepresentation': 'A2p', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'A2pp',
                'terms': [{'corepresentation': 'A1p', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'rotation/D1h#',
        'abstract_type': 'Z_2 x Z_2 x Z_2',
        'alternative_names': [{'source': 'ChenGuLiuWen2013', 'symbol': 'D_1h x Z_2^T'}],
        'centralizer': {'normalizer_index': 2, 'symbol': "D_2h1'"},
        'gap_smallgroup_id': [8, 5],
        'hermann_mauguin': "mm21'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D2#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D2h#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)]
                ],
                'record': 'rotation/C2v#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D2h#'
            }
        },
        'magnetic_type': 'II',
        'normalizer': {'index': 4, 'symbol': "D_4h1'"},
        'preimage': 'magnetic-double/2D1h-1p#',
        'symbol': "D_1h1'",
        'symmetry_number': 'rotation/D1h#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/D1h#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A1p',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '1'}], 'degree': 1}],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A2p',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A1pp',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A2pp',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/D1h#/subduction_o3/parities/g/table/0/A1p'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/D1h#/subduction_o3/parities/u/table/1/A1p'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/D1h#/subduction_o3/parities/g/table/2/A1p'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/D1h#/subduction_o3/parities/u/table/3/A1p'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/D1h#/subduction_o3/parities/g/table/4/A1p'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D1h#/subduction_o3/parities/u/table/0/A1p'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D1h#/subduction_o3/parities/g/table/1/A1p'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D1h#/subduction_o3/parities/u/table/2/A1p'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D1h#/subduction_o3/parities/g/table/3/A1p'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D1h#/subduction_o3/parities/u/table/4/A1p'
            }
        ],
        'rings': {
            'axial_even': 'rotation/D2#/invariants',
            'axial_odd': 'rotation/D2h#/invariants',
            'polar_even': 'rotation/C2v#/invariants',
            'polar_odd': 'rotation/D2h#/invariants'
        },
        'two_vectors': {
            'counts': [
                {'a': 1, 'b': 1, 'count': 0},
                {'a': 1, 'b': 2, 'count': 5},
                {'a': 1, 'b': 3, 'count': 0},
                {'a': 1, 'b': 4, 'count': 12},
                {'a': 1, 'b': 5, 'count': 0},
                {'a': 2, 'b': 1, 'count': 0},
                {'a': 2, 'b': 2, 'count': 12},
                {'a': 2, 'b': 3, 'count': 0},
                {'a': 2, 'b': 4, 'count': 27},
                {'a': 3, 'b': 1, 'count': 0},
                {'a': 3, 'b': 2, 'count': 16},
                {'a': 3, 'b': 3, 'count': 0},
                {'a': 4, 'b': 1, 'count': 0},
                {'a': 4, 'b': 2, 'count': 27},
                {'a': 5, 'b': 1, 'count': 0}
            ],
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': [
                {'a': 1, 'b': 1, 'basis': []},
                {
                    'a': 1,
                    'b': 2,
                    'basis': [
                        {'1,0,0;2,0,0': Rational(1,1)},
                        {'1,0,0;0,2,0': Rational(1,1)},
                        {'1,0,0;0,0,2': Rational(1,1)},
                        {'0,1,0;1,1,0': Rational(1,1)},
                        {'0,0,1;1,0,1': Rational(1,1)}
                    ]
                },
                {'a': 1, 'b': 3, 'basis': []},
                {'a': 2, 'b': 1, 'basis': []},
                'rotation/D1h#/invariants/vector_pairs/1/polynomials/4',
                {'a': 3, 'b': 1, 'basis': []}
            ]
        },
        'vector_pairs': [
            {
                'counts': 'rotation/D1h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/D1h#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 5},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 12},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 12},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 27},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 16},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 27},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {'1,0,0;2,0,0': Rational(1,1)},
                            {'1,0,0;0,2,0': Rational(1,1)},
                            {'1,0,0;0,0,2': Rational(1,1)},
                            {'0,1,0;1,1,0': Rational(1,1)},
                            {'0,0,1;1,0,1': Rational(1,1)}
                        ]
                    },
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/D1h#/invariants/vector_pairs/0/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D1h#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/D1h#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/D2h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/D2h#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/D2h#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/D2h#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 2},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 7},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 15},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 12},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 27},
                    {'a': 3, 'b': 1, 'count': 7},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 24},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 27},
                    {'a': 5, 'b': 1, 'count': 15}
                ],
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [{'0,1,0;0,0,1': Rational(1,1)}, {'0,0,1;0,1,0': Rational(1,1)}]
                    },
                    {'a': 1, 'b': 2, 'basis': []},
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {'1,0,0;1,1,1': Rational(1,1)},
                            {'0,1,0;2,0,1': Rational(1,1)},
                            {'0,1,0;0,2,1': Rational(1,1)},
                            {'0,1,0;0,0,3': Rational(1,1)},
                            {'0,0,1;2,1,0': Rational(1,1)},
                            {'0,0,1;0,3,0': Rational(1,1)},
                            {'0,0,1;0,1,2': Rational(1,1)}
                        ]
                    },
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/D1h#/invariants/vector_pairs/1/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {'2,1,0;0,0,1': Rational(1,1)},
                            {'2,0,1;0,1,0': Rational(1,1)},
                            {'1,1,1;1,0,0': Rational(1,1)},
                            {'0,3,0;0,0,1': Rational(1,1)},
                            {'0,2,1;0,1,0': Rational(1,1)},
                            {'0,1,2;0,0,1': Rational(1,1)},
                            {'0,0,3;0,1,0': Rational(1,1)}
                        ]
                    }
                ]
            },
            {
                'counts': 'rotation/D1h#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/D1h#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 3},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 9},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 12},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 27},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 12},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 27},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['axial_even', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {'1,0,0;0,1,1': Rational(1,1)},
                            {'0,1,0;1,0,1': Rational(1,1)},
                            {'0,0,1;1,1,0': Rational(1,1)}
                        ]
                    },
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/D1h#/invariants/vector_pairs/2/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D2h#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/D2h#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/D1h-1p.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A1p',
                'operators': {'even': [{'corepresentation': 'A1p', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 2, 2, 3]},
                    'electric-toroidal': {'count': [0, 0, 1, 1, 2]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 2], 'numerator': [0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A2p',
                'operators': {'even': [{'corepresentation': 'A1p', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 2, 2, 3]},
                    'electric-toroidal': {'count': [0, 0, 1, 1, 2]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 2], 'numerator': [0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A1pp',
                'operators': {'even': [{'corepresentation': 'A1p', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 2, 2, 3]},
                    'electric-toroidal': {'count': [0, 0, 1, 1, 2]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 2], 'numerator': [0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A2pp',
                'operators': {'even': [{'corepresentation': 'A1p', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 2, 2, 3]},
                    'electric-toroidal': {'count': [0, 0, 1, 1, 2]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [1, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 2], 'numerator': [0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1p', 'multiplicity': 3},
                        {'corepresentation': 'A2p', 'multiplicity': 1},
                        {'corepresentation': 'A1pp', 'multiplicity': 1},
                        {'corepresentation': 'A2pp', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 1},
                        {'corepresentation': 'A1pp', 'multiplicity': 1},
                        {'corepresentation': 'A2pp', 'multiplicity': 1}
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
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [3, 5, 9, 11, 15]},
                    'electric-toroidal': {'count': [1, 3, 7, 9, 13]},
                    'magnetic': {'count': [1, 3, 4, 6, 7]},
                    'magnetic-toroidal': {'count': [0, 2, 3, 5, 6]}
                },
                'series': {
                    'electric': {'denominator': [1, 2], 'numerator': [3, 2, 1]},
                    'electric-toroidal': {'denominator': [1, 2], 'numerator': [1, 2, 3]},
                    'magnetic': {'denominator': [1, 2], 'numerator': [1, 2]},
                    'magnetic-toroidal': {'denominator': [1, 2], 'numerator': [0, 2, 1]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1p', 'multiplicity': 6},
                        {'corepresentation': 'A2p', 'multiplicity': 3},
                        {'corepresentation': 'A1pp', 'multiplicity': 3},
                        {'corepresentation': 'A2pp', 'multiplicity': 3}
                    ],
                    'odd': [
                        {'corepresentation': 'A1p', 'multiplicity': 1},
                        {'corepresentation': 'A2p', 'multiplicity': 3},
                        {'corepresentation': 'A1pp', 'multiplicity': 3},
                        {'corepresentation': 'A2pp', 'multiplicity': 3}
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
                    'electric': {'count': [6, 12, 21, 27, 36]},
                    'electric-toroidal': {'count': [3, 9, 18, 24, 33]},
                    'magnetic': {'count': [3, 9, 13, 19, 23]},
                    'magnetic-toroidal': {'count': [1, 7, 11, 17, 21]}
                },
                'series': {
                    'electric': {'denominator': [1, 2], 'numerator': [6, 6, 3]},
                    'electric-toroidal': {'denominator': [1, 2], 'numerator': [3, 6, 6]},
                    'magnetic': {'denominator': [1, 2], 'numerator': [3, 6, 1]},
                    'magnetic-toroidal': {'denominator': [1, 2], 'numerator': [1, 6, 3]}
                }
            }
        ]
    },
    'permutation_representations': 'rotation/D1h#/permutation_representations',
    'schema': 'point-group-atlas/magnetic/group/1',
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {'A1p': 1, 'A1pp': 0, 'A2p': 0, 'A2pp': 0},
            {'A1p': 0, 'A1pp': 1, 'A2p': 1, 'A2pp': 1},
            {'A1p': 2, 'A1pp': 1, 'A2p': 1, 'A2pp': 1},
            {'A1p': 1, 'A1pp': 2, 'A2p': 2, 'A2pp': 2},
            {'A1p': 3, 'A1pp': 2, 'A2p': 2, 'A2pp': 2},
            {'A1p': 2, 'A1pp': 3, 'A2p': 3, 'A2pp': 3},
            {'A1p': 4, 'A1pp': 3, 'A2p': 3, 'A2pp': 3}
        ],
        'u': [
            {'A1p': 0, 'A1pp': 1, 'A2p': 0, 'A2pp': 0},
            {'A1p': 1, 'A1pp': 0, 'A2p': 1, 'A2pp': 1},
            {'A1p': 1, 'A1pp': 2, 'A2p': 1, 'A2pp': 1},
            {'A1p': 2, 'A1pp': 1, 'A2p': 2, 'A2pp': 2},
            {'A1p': 2, 'A1pp': 3, 'A2p': 2, 'A2pp': 2},
            {'A1p': 3, 'A1pp': 2, 'A2p': 3, 'A2pp': 3},
            {'A1p': 3, 'A1pp': 4, 'A2p': 3, 'A2pp': 3}
        ]
    },
    'subduction_o3': 'rotation/D1h#/subduction_o3',
    'subgroup_lattice': {
        'nodes': [
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n15',
                'order': 1,
                'record': 'rotation/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n02',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n04',
                'magnetic_type': 'II',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic/C1-1p#',
                'symbol': "C_11'"
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n05',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n06',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n07',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n08',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01', 'n04', 'n05'],
                'id': 'n09',
                'magnetic_type': 'II',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic/C2-1p#',
                'symbol': "C_21'"
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n02', 'n04', 'n06'],
                'id': 'n10',
                'magnetic_type': 'II',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n03', 'n04', 'n07'],
                'id': 'n11',
                'magnetic_type': 'II',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01', 'n06', 'n07'],
                'id': 'n12',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n02', 'n05', 'n07'],
                'id': 'n13',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n02'}
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n03', 'n05', 'n06'],
                'id': 'n14',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n03'}
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n08', 'n09', 'n10', 'n11', 'n12', 'n13', 'n14'],
                'id': 'n15',
                'magnetic_type': 'II',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A1p',
            'symmetrized_cube': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A2p',
            'symmetrized_cube': [{'corepresentation': 'A2p', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A1pp',
            'symmetrized_cube': [{'corepresentation': 'A1pp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A2pp',
            'symmetrized_cube': [{'corepresentation': 'A2pp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'rotation/D1h#/character_table/irreps',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 5, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 9, '2,1': 0, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 12, '3,1': 7},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 5, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1p',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 5, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 9, '2,1': 0, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 12, '3,1': 7},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 5, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A2p',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 5, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 9, '2,1': 0, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 12, '3,1': 7},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 5, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1pp',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 5, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 9, '2,1': 0, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 12, '3,1': 7},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 5, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A2pp',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 7, '1,2': 15, '1,3': 23, '2,1': 28, '2,2': 60, '3,1': 23},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 15, '1,2': 15, '1,3': 48, '2,1': 15, '2,2': 60, '3,1': 48},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 13, '1,2': 13, '1,3': 44, '2,1': 15, '2,2': 60, '3,1': 44},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 6, '1,2': 28, '1,3': 21, '2,1': 13, '2,2': 60, '3,1': 21},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [3, 0, 3]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [3, 3, 3]},
                'polar_even': {'denominator': [1, 2, 2], 'numerator': [3, 2, 1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [3, 2, 3, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 23, '1,2': 48, '1,3': 76, '2,1': 69, '2,2': 144, '3,1': 76},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 36, '1,2': 48, '1,3': 117, '2,1': 48, '2,2': 144, '3,1': 117},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 33, '1,2': 44, '1,3': 111, '2,1': 48, '2,2': 144, '3,1': 111},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 21, '1,2': 69, '1,3': 72, '2,1': 44, '2,2': 144, '3,1': 72},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [6, 3, 6]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [6, 9, 9, 1]},
                'polar_even': {'denominator': [1, 2, 2], 'numerator': [6, 6, 3]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [6, 7, 9, 3]}
            }
        }
    ]
}
