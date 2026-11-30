# 2C1h-C1 (2C_1h(C_1)): data/json/2C1h-C1.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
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
        'corepresentations': ['A', 'A1h'],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': 'A1h',
                'couplings': [
                    {
                        'c': 'A1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C1#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1h',
                'b': 'A1h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C1#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [[Rational(1,1), Rational(-1,1)]],
        'classes': [['E'], ['bE']],
        'rows': [['A1h']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A1h'
        }
    ],
    'frame': 'magnetic/C1h-C1#/frame',
    'fusion': {
        'corepresentations': ['A', 'A1h'],
        'products': [
            {'a': 'A', 'b': 'A1h', 'terms': [{'corepresentation': 'A1h', 'multiplicity': 1}]},
            {'a': 'A1h', 'b': 'A1h', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]}
        ]
    },
    'group': {
        'G': 'double/2C1h#',
        'H': 'double/2C1#',
        'abstract_type': 'Z_2 x Z_2',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/C1h-C1#',
        'gap_smallgroup_id': [4, 2],
        'hermann_mauguin': "^dm'",
        'magnetic_type': 'III',
        'node': 'n01',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2D_infh1'"},
        'symbol': '2C_1h(C_1)'
    },
    'level_operators': [],
    'monomorphism': {'map': [0, 1]},
    'representative': 2,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'sh', 'elements': [2], 'sign': -1},
        {'class': 'bsh', 'elements': [3], 'sign': -1}
    ],
    'splitting': [{'irrep': 'E1hp', 'terms': [{'corepresentation': 'A1h', 'multiplicity': 2}]}],
    'subduction_corepresentations': {
        'g': [{'A1h': 2}, {'A1h': 4}, {'A1h': 6}, {'A1h': 8}, {'A1h': 10}, {'A1h': 12}, {'A1h': 14}],
        'twoJ_max': 13,
        'u': [{'A1h': 2}, {'A1h': 4}, {'A1h': 6}, {'A1h': 8}, {'A1h': 10}, {'A1h': 12}, {'A1h': 14}]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/C1h-C1#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n04',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n04',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n04',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n04',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n04',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n04',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n04',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n04',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n04',
                'class_size': 1,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n04',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A1h',
            'symmetrized_cube': [{'corepresentation': 'A1h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2C1#/character_table/irreps',
    'vector_corepresentations': 'magnetic/C1h-C1#/corepresentations',
    'vector_products': 'magnetic/C1h-C1#/fusion'
}
