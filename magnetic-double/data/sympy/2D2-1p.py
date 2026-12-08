# 2D2-1p (2D_21'): data/json/2D2-1p.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': False,
            'class': 'E',
            'element_order': 4,
            'inverse_class': 'bE',
            'power_map': 'bE'
        },
        {
            'ambivalent': False,
            'class': 'bE',
            'element_order': 4,
            'inverse_class': 'E',
            'power_map': 'bE'
        },
        {
            'ambivalent': True,
            'class': 'C2',
            'element_order': 2,
            'inverse_class': 'C2',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'C2p',
            'element_order': 2,
            'inverse_class': 'C2p',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'C2pp',
            'element_order': 2,
            'inverse_class': 'C2pp',
            'power_map': 'E'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A', 'B1', 'B2', 'B3', 'E1h'],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D2#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D2#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D2#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B3',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D2#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D2#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D2#/clebsch_gordan/products/4/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D2#/clebsch_gordan/products/4/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D2#/clebsch_gordan/products/4/couplings/3',
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [[Rational(2,1), Rational(-2,1), Rational(0,1), Rational(0,1), Rational(0,1)]],
        'classes': [['E'], ['bE'], ['C2'], ['C2p'], ['C2pp']],
        'rows': [['E1h']]
    },
    'corepresentations': [
        {
            'N': 'double/2D2#/clebsch_gordan/products/4/couplings/0',
            'case': 'a',
            'irrep': 'E1h'
        }
    ],
    'fusion': {
        'corepresentations': ['A', 'B1', 'B2', 'B3', 'E1h'],
        'products': [
            {'a': 'A', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'B1', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'B2', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'B3', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {
                'a': 'E1h',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 1},
                    {'corepresentation': 'B1', 'multiplicity': 1},
                    {'corepresentation': 'B2', 'multiplicity': 1},
                    {'corepresentation': 'B3', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2D2#',
        'abstract_type': '(Z_4 x Z_2) : Z_2',
        'centralizer': {'normalizer_index': 24, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D2-1p#',
        'gap_smallgroup_id': [16, 13],
        'hermann_mauguin': "^d2221'",
        'magnetic_type': 'II',
        'normalizer': {'index': 12, 'symbol': "2O_h1'"},
        'symbol': "2D_21'",
        'symmetry_number': 'rotation/D2#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 4},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 6}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 12,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(-1,1)},
                    {'exponents': [0, 3, 0], 'value': Rational(-4,1)},
                    {'exponents': [2, 1, 0], 'value': Rational(1,1)}
                ]
            },
            'ring': 'double/2D2#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 2
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 4
                        }
                    ],
                    'irrep': 'B1',
                    'module': 'double/2D2#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 4}
                    ],
                    'irrep': 'B2',
                    'module': 'double/2D2#/invariants/binary/semi_invariants/1'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 2
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 4
                        }
                    ],
                    'irrep': 'B3',
                    'module': 'double/2D2#/invariants/binary/semi_invariants/2'
                }
            ]
        },
        'molien': 'double/2D2#/invariants/molien',
        'two_vectors': 'magnetic/D2-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D2-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D2-1p.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E1h',
                'operators': {
                    'even': [{'corepresentation': 'A', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'B1', 'multiplicity': 1},
                        {'corepresentation': 'B2', 'multiplicity': 1},
                        {'corepresentation': 'B3', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1, 2], 'magnetic-toroidal': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 1, 3]},
                    'electric-toroidal': {'count': [1, 0, 2, 1, 3]},
                    'magnetic': {'count': [0, 3, 3, 6, 6]},
                    'magnetic-toroidal': {'count': [0, 3, 3, 6, 6]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [1, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 2], 'numerator': [0, 3]},
                    'magnetic-toroidal': {'denominator': [1, 2], 'numerator': [0, 3]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'even': [{'corepresentation': 'A', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'B1', 'multiplicity': 1},
                        {'corepresentation': 'B2', 'multiplicity': 1},
                        {'corepresentation': 'B3', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1, 2], 'magnetic-toroidal': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 1, 3]},
                    'electric-toroidal': {'count': [1, 0, 2, 1, 3]},
                    'magnetic': {'count': [0, 3, 3, 6, 6]},
                    'magnetic-toroidal': {'count': [0, 3, 3, 6, 6]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [1, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 2], 'numerator': [0, 3]},
                    'magnetic-toroidal': {'denominator': [1, 2], 'numerator': [0, 3]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A', 'multiplicity': 3},
                        {'corepresentation': 'B1', 'multiplicity': 1},
                        {'corepresentation': 'B2', 'multiplicity': 1},
                        {'corepresentation': 'B3', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A', 'multiplicity': 1},
                        {'corepresentation': 'B1', 'multiplicity': 3},
                        {'corepresentation': 'B2', 'multiplicity': 3},
                        {'corepresentation': 'B3', 'multiplicity': 3}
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
                    'electric': {'count': [3, 3, 9, 9, 15]},
                    'electric-toroidal': {'count': [3, 3, 9, 9, 15]},
                    'magnetic': {'count': [1, 9, 11, 19, 21]},
                    'magnetic-toroidal': {'count': [1, 9, 11, 19, 21]}
                },
                'series': {
                    'electric': {'denominator': [1, 2], 'numerator': [3, 0, 3]},
                    'electric-toroidal': {'denominator': [1, 2], 'numerator': [3, 0, 3]},
                    'magnetic': {'denominator': [1, 2], 'numerator': [1, 8, 1]},
                    'magnetic-toroidal': {'denominator': [1, 2], 'numerator': [1, 8, 1]}
                }
            }
        ]
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'spin_orbitals': 'double/2D2#/spin_orbitals',
    'subduction_corepresentations': {
        'g': [{'E1h': 1}, {'E1h': 2}, {'E1h': 3}, {'E1h': 4}, {'E1h': 5}, {'E1h': 6}, {'E1h': 7}],
        'twoJ_max': 13,
        'u': [{'E1h': 1}, {'E1h': 2}, {'E1h': 3}, {'E1h': 4}, {'E1h': 5}, {'E1h': 6}, {'E1h': 7}]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D2-1p#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n19',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n19',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n19',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n19',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n13',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n13',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n14',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n14',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n19',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n14',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n19',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n19',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n19',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n19',
                'order': 4,
                'record': 'magnetic-double/2C1-1p#',
                'symbol': "2C_11'"
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n01', 'n02'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n19',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n14',
                'class_size': 1,
                'covers': ['n01', 'n03'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n19',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01', 'n04'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n19',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n05', 'n06', 'n07'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n19',
                'order': 8,
                'record': 'double/2D2#',
                'symbol': '2D_2'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n05', 'n08', 'n09'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n19',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n14',
                'class_size': 1,
                'covers': ['n06', 'n08', 'n10'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n10',
                'normal': True,
                'normalizer': 'n19',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n07', 'n08', 'n11'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n19',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n05', 'n10', 'n11'],
                'id': 'n16',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n19',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n06', 'n09', 'n11'],
                'id': 'n17',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': True,
                'normalizer': 'n19',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n07', 'n09', 'n10'],
                'id': 'n18',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': True,
                'normalizer': 'n19',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n12', 'n13', 'n14', 'n15', 'n16', 'n17', 'n18'],
                'id': 'n19',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n15',
                'normal': True,
                'normalizer': 'n19',
                'order': 16,
                'record': 'magnetic-double/2D2-1p#',
                'symbol': "2D_21'"
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': 'E1h',
            'symmetrized_cube': [{'corepresentation': 'E1h', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'B1', 'multiplicity': 1},
                {'corepresentation': 'B2', 'multiplicity': 1},
                {'corepresentation': 'B3', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2D2#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D2-1p#/corepresentations',
    'vector_products': 'magnetic/D2-1p#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 6, '1,2': 15, '1,3': 21, '2,1': 3, '2,2': 12, '3,1': 21},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 15, '1,3': 9, '2,1': 15, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 15, '1,3': 9, '2,1': 15, '2,2': 12, '3,1': 9},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 6, '1,2': 3, '1,3': 21, '2,1': 15, '2,2': 12, '3,1': 21},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1h',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 3]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 3]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 6, '1,2': 15, '1,3': 21, '2,1': 3, '2,2': 12, '3,1': 21},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 15, '1,3': 9, '2,1': 15, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 15, '1,3': 9, '2,1': 15, '2,2': 12, '3,1': 9},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 6, '1,2': 3, '1,3': 21, '2,1': 15, '2,2': 12, '3,1': 21},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 3]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 3]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 21, '1,2': 48, '1,3': 72, '2,1': 24, '2,2': 60, '3,1': 72},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 15, '1,2': 48, '1,3': 48, '2,1': 48, '2,2': 60, '3,1': 48},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 15, '1,2': 48, '1,3': 48, '2,1': 48, '2,2': 60, '3,1': 48},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 21, '1,2': 24, '1,3': 72, '2,1': 48, '2,2': 60, '3,1': 72},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [3, 0, 3]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [3, 9, 3, 1]},
                'polar_even': {'denominator': [1, 2, 2], 'numerator': [3, 0, 3]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [3, 9, 3, 1]}
            }
        }
    ]
}
