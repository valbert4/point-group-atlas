# C1 (C_1): data/json/C1.json as a Python dict of SymPy values.
# Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors).
from sympy import I, Rational, S, exp, pi

o3d = {
    'elements': {'count': 1, 'lift_bits': [0]},
    'group': {
        'alternative_names': [],
        'altmann_T': 1,
        'centralizer': {'normalizer_index': 1, 'symbol': 'Pin^-(3)'},
        'conway_smith': '1C_1',
        'hermann_mauguin': '1',
        'image': 'rotation/C1#',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': 'Pin^-(3)'},
        'order': 1,
        'section_of': 'double/2C1#',
        'symbol': 'C_1',
        'symmetry_number': 'rotation/C1#/group/symmetry_number'
    },
    'invariants': {'vector_pairs': 'rotation/C1#/invariants/vector_pairs'},
    'orbifold': 'rotation/C1#/orbifold',
    'schema': 'point-group-atlas/double/section/1',
    'subgroup_lattice': {
        'counts': {
            'double_classes': 1,
            'double_classes_by_order': {'1': 1},
            'g_classes': 1,
            'g_classes_by_order': {'1': 1},
            'subgroups': 1
        },
        'edges': [],
        'nodes': [
            {
                'centralizer': {'elements': [0], 'node': 'n00'},
                'class_size': 1,
                'double_class': 'C1',
                'double_symbol': 'C_1',
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0]}],
                    'representative': {'class_ids': ['E'], 'elements': [0], 'poles': [{'kind': 'none'}], 'symbols': ['E']}
                },
                'id': 'n00',
                'index': 1,
                'normal': True,
                'normalizer': {'elements': [0], 'node': 'n00'},
                'normalizer_order': 1,
                'order': 1
            }
        ]
    }
}
