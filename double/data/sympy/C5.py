# C5 (C_5): data/json/C5.json as a Python dict of SymPy values.
# Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors).
from sympy import I, Rational, S, exp, pi

o3d = {
    'elements': {'count': 5, 'lift_bits': [0, 1, 0, 0, 1]},
    'group': {
        'alternative_names': [],
        'altmann_T': 5,
        'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
        'conway_smith': '1C_5',
        'hermann_mauguin': '5',
        'image': 'rotation/C5#',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
        'order': 5,
        'section_of': 'double/2C5#',
        'symbol': 'C_5',
        'symmetry_number': 'rotation/C5#/group/symmetry_number'
    },
    'invariants': {'vector_pairs': 'rotation/C5#/invariants/vector_pairs'},
    'orbifold': 'rotation/C5#/orbifold',
    'schema': 'point-group-atlas/double/section/1',
    'subgroup_lattice': {
        'counts': {
            'double_classes': 2,
            'double_classes_by_order': {'1': 1, '5': 1},
            'g_classes': 2,
            'g_classes_by_order': {'1': 1, '5': 1},
            'subgroups': 2
        },
        'edges': [
            {
                'embeddings_in_upper': 1,
                'index': 5,
                'lower': 'n00',
                'upper': 'n01',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0],
                    'lower_poles': [{'kind': 'none'}],
                    'lower_symbols': ['E'],
                    'upper_elements': [0, 1, 2, 3, 4]
                }
            }
        ],
        'nodes': [
            {
                'centralizer': {'elements': [0, 1, 2, 3, 4], 'node': 'n01'},
                'class_size': 1,
                'double_class': 'C1',
                'double_symbol': 'C_1',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0]}],
                    'representative': {'class_ids': ['E'], 'elements': [0], 'poles': [{'kind': 'none'}], 'symbols': ['E']}
                },
                'id': 'n00',
                'index': 5,
                'normal': True,
                'normalizer': {'elements': [0, 1, 2, 3, 4], 'node': 'n01'},
                'normalizer_order': 5,
                'order': 1
            },
            {
                'centralizer': {'elements': [0, 1, 2, 3, 4], 'node': 'n01'},
                'class_size': 1,
                'double_class': 'C5',
                'double_symbol': 'C_5',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 1, 2, 3, 4]}],
                    'representative': {
                        'class_ids': ['C5', 'C52', 'C53', 'C54', 'E'],
                        'elements': [0, 1, 2, 3, 4],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'C_5', 'C_5^2', 'C_5^3', 'C_5^4']
                    }
                },
                'id': 'n01',
                'index': 1,
                'normal': True,
                'normalizer': {'elements': [0, 1, 2, 3, 4], 'node': 'n01'},
                'normalizer_order': 5,
                'order': 5
            }
        ]
    }
}
