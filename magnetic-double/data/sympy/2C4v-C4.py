# 2C4v-C4 (2C_4v(C_4)): data/json/2C4v-C4.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': True,
            'class': 'sv',
            'element_order': 2,
            'inverse_class': 'sv',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'sd',
            'element_order': 2,
            'inverse_class': 'sd',
            'power_map': 'E'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A', 'B', '1E1', '2E1', '1E1h', '2E1h', '1E3h', '2E3h'],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8)))
            ]
        ],
        'classes': [['E'], ['bE'], ['C4'], ['bC4'], ['C2'], ['bC2'], ['C43'], ['bC43']],
        'rows': [['1E1h'], ['2E1h'], ['1E3h'], ['2E3h']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E1h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E1h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E3h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E3h'
        }
    ],
    'frame': 'magnetic/C4v-C4#/frame',
    'fusion': {
        'corepresentations': ['A', 'B', '1E1', '2E1', '1E1h', '2E1h', '1E3h', '2E3h'],
        'products': [
            {'a': 'A', 'b': '1E1h', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E1h', 'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E3h', 'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E3h', 'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E1h', 'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]},
            {'a': 'B', 'b': '2E1h', 'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E3h', 'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]},
            {'a': 'B', 'b': '2E3h', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]},
            {
                'a': '1E1',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {'a': '1E1h', 'b': '2E1h', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {'a': '1E1h', 'b': '1E3h', 'terms': [{'corepresentation': 'B', 'multiplicity': 1}]},
            {
                'a': '1E1h',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {'a': '2E1h', 'b': '2E3h', 'terms': [{'corepresentation': 'B', 'multiplicity': 1}]},
            {
                'a': '1E3h',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {'a': '1E3h', 'b': '2E3h', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': '2E3h',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'double/2C4v#',
        'H': 'double/2C4#',
        'abstract_type': 'Dih(16)',
        'centralizer': {'normalizer_index': 16, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/C4v-C4#',
        'gap_smallgroup_id': [16, 7],
        'hermann_mauguin': "^d4m'm'",
        'magnetic_type': 'III',
        'node': 'n05',
        'normalizer': {'index': 8, 'symbol': "2D_8h1'"},
        'symbol': '2C_4v(C_4)'
    },
    'level_operators': [],
    'monomorphism': {'map': [0, 1, 2, 3, 6, 7, 4, 5]},
    'representative': 8,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C4', 'elements': [2, 4], 'sign': 1},
        {'class': 'bC4', 'elements': [3, 5], 'sign': 1},
        {'class': 'C2', 'elements': [6, 7], 'sign': 1},
        {'class': 'sv', 'elements': [8, 9, 10, 11], 'sign': -1},
        {'class': 'sd', 'elements': [12, 13, 14, 15], 'sign': -1}
    ],
    'splitting': [
        {
            'irrep': 'E1h',
            'terms': [
                {'corepresentation': '1E1h', 'multiplicity': 1},
                {'corepresentation': '2E1h', 'multiplicity': 1}
            ]
        },
        {
            'irrep': 'E3h',
            'terms': [
                {'corepresentation': '1E3h', 'multiplicity': 1},
                {'corepresentation': '2E3h', 'multiplicity': 1}
            ]
        }
    ],
    'subduction_corepresentations': {
        'g': [
            {'1E1h': 1, '1E3h': 0, '2E1h': 1, '2E3h': 0},
            {'1E1h': 1, '1E3h': 1, '2E1h': 1, '2E3h': 1},
            {'1E1h': 1, '1E3h': 2, '2E1h': 1, '2E3h': 2},
            {'1E1h': 2, '1E3h': 2, '2E1h': 2, '2E3h': 2},
            {'1E1h': 3, '1E3h': 2, '2E1h': 3, '2E3h': 2},
            {'1E1h': 3, '1E3h': 3, '2E1h': 3, '2E3h': 3},
            {'1E1h': 3, '1E3h': 4, '2E1h': 3, '2E3h': 4}
        ],
        'twoJ_max': 13,
        'u': [
            {'1E1h': 1, '1E3h': 0, '2E1h': 1, '2E3h': 0},
            {'1E1h': 1, '1E3h': 1, '2E1h': 1, '2E3h': 1},
            {'1E1h': 1, '1E3h': 2, '2E1h': 1, '2E3h': 2},
            {'1E1h': 2, '1E3h': 2, '2E1h': 2, '2E3h': 2},
            {'1E1h': 3, '1E3h': 2, '2E1h': 3, '2E3h': 2},
            {'1E1h': 3, '1E3h': 3, '2E1h': 3, '2E3h': 3},
            {'1E1h': 3, '1E3h': 4, '2E1h': 3, '2E3h': 4}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/C4v-C4#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n10',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n10',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n10',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n10',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n05',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n05',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n06',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n06',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n10',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n05',
                'class_size': 2,
                'covers': ['n01', 'n02'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n08',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n06',
                'class_size': 2,
                'covers': ['n01', 'n03'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n09',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n04'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n10',
                'order': 8,
                'record': 'double/2C4#',
                'symbol': '2C_4'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n04', 'n05'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n10',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n04', 'n06'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n10',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n07', 'n08', 'n09'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n10',
                'order': 16,
                'record': 'magnetic-double/2C4v-C4#',
                'symbol': '2C_4v(C_4)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E1h',
            'symmetrized_cube': [{'corepresentation': '1E3h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E1h',
            'symmetrized_cube': [{'corepresentation': '2E3h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E3h',
            'symmetrized_cube': [{'corepresentation': '1E1h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E3h',
            'symmetrized_cube': [{'corepresentation': '2E1h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E1', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2C4#/character_table/irreps',
    'vector_corepresentations': 'magnetic/C4v-C4#/corepresentations',
    'vector_products': 'magnetic/C4v-C4#/fusion'
}
