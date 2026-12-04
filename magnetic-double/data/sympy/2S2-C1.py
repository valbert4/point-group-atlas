# 2S2-C1 (2S_2(C_1)): data/json/2S2-C1.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': False,
            'class': 'i',
            'element_order': 4,
            'inverse_class': 'bi',
            'power_map': 'bE'
        },
        {
            'ambivalent': False,
            'class': 'bi',
            'element_order': 4,
            'inverse_class': 'i',
            'power_map': 'bE'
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
                        'N': Rational(2,1),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'exchange-symmetric, row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric, row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A',
                        'kappa': 3,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric, row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A',
                        'kappa': 4,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [[Rational(2,1), Rational(-2,1)]],
        'classes': [['E'], ['bE']],
        'rows': [['A1h', 'A1h']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'b',
            'indicator': -1,
            'irrep': 'A1h'
        }
    ],
    'frame': 'magnetic/S2-C1#/frame',
    'fusion': {
        'corepresentations': ['A', 'A1h'],
        'products': [
            {'a': 'A', 'b': 'A1h', 'terms': [{'corepresentation': 'A1h', 'multiplicity': 1}]},
            {'a': 'A1h', 'b': 'A1h', 'terms': [{'corepresentation': 'A', 'multiplicity': 4}]}
        ]
    },
    'group': {
        'G': 'double/2S2#',
        'H': 'double/2C1#',
        'abstract_type': 'Z_4',
        'centralizer': {'normalizer_index': 1, 'symbol': "Pin^-(3)1'"},
        'cover_of': 'magnetic/S2-C1#',
        'gap_smallgroup_id': [4, 1],
        'hermann_mauguin': "^d-1'",
        'magnetic_type': 'III',
        'node': 'n01',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "Pin^-(3)1'"},
        'symbol': '2S_2(C_1)'
    },
    'level_operators': [
        {
            'corepresentation': 'A1h',
            'terms': [{'irrep': 'Ag', 'multiplicity': 1}, {'irrep': 'Au', 'multiplicity': 3}]
        }
    ],
    'monomorphism': {'map': [0, 1]},
    'representative': 2,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'i', 'elements': [2], 'sign': -1},
        {'class': 'bi', 'elements': [3], 'sign': -1}
    ],
    'splitting': [
        {'irrep': 'A1hg', 'terms': [{'corepresentation': 'A1h', 'multiplicity': 1}]},
        {'irrep': 'A1hu', 'terms': [{'corepresentation': 'A1h', 'multiplicity': 1}]}
    ],
    'subduction_corepresentations': {
        'g': [{'A1h': 1}, {'A1h': 2}, {'A1h': 3}, {'A1h': 4}, {'A1h': 5}, {'A1h': 6}, {'A1h': 7}],
        'twoJ_max': 13,
        'u': [{'A1h': 1}, {'A1h': 2}, {'A1h': 3}, {'A1h': 4}, {'A1h': 5}, {'A1h': 6}, {'A1h': 7}]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/S2-C1#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n02',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n02',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n02',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n02',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n02',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n02',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n02',
                'order': 4,
                'record': 'magnetic-double/2S2-C1#',
                'symbol': '2S_2(C_1)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}],
            'corepresentation': 'A1h',
            'symmetrized_cube': [{'corepresentation': 'A1h', 'multiplicity': 2}],
            'symmetrized_square': [{'corepresentation': 'A', 'multiplicity': 3}]
        }
    ],
    'unitary_irreps': 'double/2C1#/character_table/irreps',
    'vector_corepresentations': 'magnetic/S2-C1#/corepresentations',
    'vector_products': 'magnetic/S2-C1#/fusion'
}
