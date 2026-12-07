# C7 (C_7): data/json/C7.json as a Python dict of SymPy values.
# Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors).
from sympy import I, Rational, S, exp, pi

o3d = {
    'elements': {'count': 7, 'lift_bits': [0, 1, 0, 1, 1, 0, 1]},
    'group': {
        'alternative_names': [],
        'altmann_T': 7,
        'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
        'conway_smith': '1C_7',
        'hermann_mauguin': '7',
        'image': 'rotation/C7#',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
        'order': 7,
        'section_of': 'double/2C7#',
        'symbol': 'C_7',
        'symmetry_number': 'rotation/C7#/group/symmetry_number'
    },
    'invariants': {'vector_pairs': 'rotation/C7#/invariants/vector_pairs'},
    'orbifold': 'rotation/C7#/orbifold',
    'schema': 'point-group-atlas/double/section/1',
    'subgroup_lattice': {
        'counts': {
            'double_classes': 2,
            'double_classes_by_order': {'1': 1, '7': 1},
            'g_classes': 2,
            'g_classes_by_order': {'1': 1, '7': 1},
            'subgroups': 2
        },
        'edges': [
            {
                'embeddings_in_upper': 1,
                'index': 7,
                'lower': 'n00',
                'upper': 'n01',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0],
                    'lower_poles': [{'kind': 'none'}],
                    'lower_symbols': ['E'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6]
                }
            }
        ],
        'nodes': [
            {
                'centralizer': {'elements': [0, 1, 2, 3, 4, 5, 6], 'node': 'n01'},
                'class_size': 1,
                'double_class': 'C1',
                'double_symbol': 'C_1',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0]}],
                    'representative': {'class_ids': ['E'], 'elements': [0], 'poles': [{'kind': 'none'}], 'symbols': ['E']}
                },
                'id': 'n00',
                'index': 7,
                'normal': True,
                'normalizer': {'elements': [0, 1, 2, 3, 4, 5, 6], 'node': 'n01'},
                'normalizer_order': 7,
                'order': 1
            },
            {
                'centralizer': {'elements': [0, 1, 2, 3, 4, 5, 6], 'node': 'n01'},
                'class_size': 1,
                'double_class': 'C7',
                'double_symbol': 'C_7',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 1, 2, 3, 4, 5, 6]}
                    ],
                    'representative': {
                        'class_ids': ['C7', 'C72', 'C73', 'C74', 'C75', 'C76', 'E'],
                        'elements': [0, 1, 2, 3, 4, 5, 6],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'C_7', 'C_7^2', 'C_7^3', 'C_7^4', 'C_7^5', 'C_7^6']
                    }
                },
                'id': 'n01',
                'index': 1,
                'normal': True,
                'normalizer': {'elements': [0, 1, 2, 3, 4, 5, 6], 'node': 'n01'},
                'normalizer_order': 7,
                'order': 7
            }
        ]
    }
}
