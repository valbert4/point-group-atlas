# 2C2v-C1v (2C_2v(C_1v)): data/json/2C2v-C1v.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': True,
            'class': 'C2',
            'element_order': 2,
            'inverse_class': 'C2',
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
        'corepresentations': ['Ap', 'App', '1E1h', '2E1h'],
        'kind': 'table',
        'products': [
            {
                'a': 'Ap',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C1v#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C1v#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C1v#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C1v#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C1v#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': 'Ap',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C1v#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C1v#/clebsch_gordan/products/6/couplings/0',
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
            ]
        ],
        'classes': [['E'], ['bE'], ['sv'], ['bsv']],
        'rows': [['1E1h'], ['2E1h']]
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
        }
    ],
    'frame': 'magnetic/C2v-C1v#/frame',
    'fusion': {
        'corepresentations': ['Ap', 'App', '1E1h', '2E1h'],
        'products': [
            {
                'a': 'Ap',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E1h',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '2E1h',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E1h',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'double/2C2v#',
        'H': 'double/2C1v#',
        'abstract_type': 'Dih(8)',
        'centralizer': {'normalizer_index': 4, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/C2v-C1v#',
        'gap_smallgroup_id': [8, 3],
        'hermann_mauguin': "^dm'm2'",
        'magnetic_type': 'III',
        'node': 'n03',
        'normalizer': {'index': 4, 'symbol': "2D_2h1'"},
        'symbol': '2C_2v(C_1v)'
    },
    'level_operators': [],
    'monomorphism': {'map': [0, 1, 4, 5]},
    'representative': 2,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C2', 'elements': [2, 3], 'sign': -1},
        {'class': 'sv', 'elements': [4, 5], 'sign': 1},
        {'class': 'sd', 'elements': [6, 7], 'sign': -1}
    ],
    'splitting': [
        {
            'irrep': 'E1h',
            'terms': [
                {'corepresentation': '1E1h', 'multiplicity': 1},
                {'corepresentation': '2E1h', 'multiplicity': 1}
            ]
        }
    ],
    'subduction_corepresentations': {
        'g': [
            {'1E1h': 1, '2E1h': 1},
            {'1E1h': 2, '2E1h': 2},
            {'1E1h': 3, '2E1h': 3},
            {'1E1h': 4, '2E1h': 4},
            {'1E1h': 5, '2E1h': 5},
            {'1E1h': 6, '2E1h': 6},
            {'1E1h': 7, '2E1h': 7}
        ],
        'twoJ_max': 13,
        'u': [
            {'1E1h': 1, '2E1h': 1},
            {'1E1h': 2, '2E1h': 2},
            {'1E1h': 3, '2E1h': 3},
            {'1E1h': 4, '2E1h': 4},
            {'1E1h': 5, '2E1h': 5},
            {'1E1h': 6, '2E1h': 6},
            {'1E1h': 7, '2E1h': 7}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/C2v-C1v#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n07',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n07',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n04',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n04',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n06',
                'class_size': 2,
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
                'centralizer': 'n04',
                'class_size': 1,
                'covers': ['n01', 'n02'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n07',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n05',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n07',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n06',
                'class_size': 1,
                'covers': ['n01', 'n03'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n07',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n04', 'n05', 'n06'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n07',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E1h',
            'symmetrized_cube': [{'corepresentation': '2E1h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'App', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E1h',
            'symmetrized_cube': [{'corepresentation': '1E1h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'App', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2C1v#/character_table/irreps',
    'vector_corepresentations': 'magnetic/C2v-C1v#/corepresentations',
    'vector_products': 'magnetic/C2v-C1v#/fusion'
}
