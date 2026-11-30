# 2C2h-S2 (2C_2h(S_2)): data/json/2C2h-S2.json as a Python dict of SymPy values.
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
            'class': 'bC2',
            'element_order': 2,
            'inverse_class': 'bC2',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'sh',
            'element_order': 2,
            'inverse_class': 'sh',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'bsh',
            'element_order': 2,
            'inverse_class': 'bsh',
            'power_map': 'E'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['Ag', 'Au', 'A1hg', 'A1hu'],
        'kind': 'table',
        'products': [
            {
                'a': 'Ag',
                'b': 'A1hg',
                'couplings': [
                    {
                        'c': 'A1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S2#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': 'A1hu',
                'couplings': [
                    {
                        'c': 'A1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S2#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': 'A1hg',
                'couplings': [
                    {
                        'c': 'A1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S2#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': 'A1hu',
                'couplings': [
                    {
                        'c': 'A1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S2#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1hg',
                'b': 'A1hg',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S2#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1hg',
                'b': 'A1hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S2#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1hu',
                'b': 'A1hu',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S2#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [
            [Rational(1,1), Rational(-1,1), Rational(1,1), Rational(-1,1)],
            [Rational(1,1), Rational(-1,1), Rational(-1,1), Rational(1,1)]
        ],
        'classes': [['E'], ['bE'], ['i'], ['bi']],
        'rows': [['A1hg'], ['A1hu']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A1hg'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A1hu'
        }
    ],
    'frame': 'magnetic/C2h-S2#/frame',
    'fusion': {
        'corepresentations': ['Ag', 'Au', 'A1hg', 'A1hu'],
        'products': [
            {
                'a': 'Ag',
                'b': 'A1hg',
                'terms': [{'corepresentation': 'A1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': 'A1hu',
                'terms': [{'corepresentation': 'A1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': 'A1hg',
                'terms': [{'corepresentation': 'A1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': 'A1hu',
                'terms': [{'corepresentation': 'A1hg', 'multiplicity': 1}]
            },
            {
                'a': 'A1hg',
                'b': 'A1hg',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': 'A1hg',
                'b': 'A1hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': 'A1hu',
                'b': 'A1hu',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'double/2C2h#',
        'H': 'double/2S2#',
        'abstract_type': 'Z_2 x Z_2 x Z_2',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/C2h-S2#',
        'gap_smallgroup_id': [8, 5],
        'hermann_mauguin': "^d2'/m'",
        'magnetic_type': 'III',
        'node': 'n05',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2D_infh1'"},
        'symbol': '2C_2h(S_2)'
    },
    'level_operators': [],
    'monomorphism': {'map': [0, 1, 4, 5]},
    'representative': 2,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C2', 'elements': [2], 'sign': -1},
        {'class': 'bC2', 'elements': [3], 'sign': -1},
        {'class': 'i', 'elements': [4], 'sign': 1},
        {'class': 'bi', 'elements': [5], 'sign': 1},
        {'class': 'sh', 'elements': [6], 'sign': -1},
        {'class': 'bsh', 'elements': [7], 'sign': -1}
    ],
    'splitting': [
        {'irrep': '1E1hg', 'terms': [{'corepresentation': 'A1hg', 'multiplicity': 2}]},
        {'irrep': '1E1hu', 'terms': [{'corepresentation': 'A1hu', 'multiplicity': 2}]}
    ],
    'subduction_corepresentations': {
        'g': [
            {'A1hg': 2, 'A1hu': 0},
            {'A1hg': 4, 'A1hu': 0},
            {'A1hg': 6, 'A1hu': 0},
            {'A1hg': 8, 'A1hu': 0},
            {'A1hg': 10, 'A1hu': 0},
            {'A1hg': 12, 'A1hu': 0},
            {'A1hg': 14, 'A1hu': 0}
        ],
        'twoJ_max': 13,
        'u': [
            {'A1hg': 0, 'A1hu': 2},
            {'A1hg': 0, 'A1hu': 4},
            {'A1hg': 0, 'A1hu': 6},
            {'A1hg': 0, 'A1hu': 8},
            {'A1hg': 0, 'A1hu': 10},
            {'A1hg': 0, 'A1hu': 12},
            {'A1hg': 0, 'A1hu': 14}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/C2h-S2#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n15',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'double/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n05',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'double/S2b#',
                'symbol': 'S_2b'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n06',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n07',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01', 'n04', 'n05'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'double/2S2#',
                'symbol': '2S_2'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01', 'n06', 'n07'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n02', 'n04', 'n06'],
                'id': 'n11',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n02', 'n05', 'n07'],
                'id': 'n12',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n03', 'n04', 'n07'],
                'id': 'n13',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n03', 'n05', 'n06'],
                'id': 'n14',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n08', 'n09', 'n10', 'n11', 'n12', 'n13', 'n14'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A1hg',
            'symmetrized_cube': [{'corepresentation': 'A1hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A1hu',
            'symmetrized_cube': [{'corepresentation': 'A1hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2S2#/character_table/irreps',
    'vector_corepresentations': 'magnetic/C2h-S2#/corepresentations',
    'vector_products': 'magnetic/C2h-S2#/fusion'
}
