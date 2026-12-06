# C9h-C9 (C_9h(C_9)): data/json/C9h-C9.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'corepresentation_table': 'magnetic/C9h-C9#/corepresentation_table',
    'corepresentations': 'magnetic/C9h-C9#/corepresentations',
    'elements': {
        'count': 18,
        'lift_bits': [0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1]
    },
    'frame': 'magnetic/C9h-C9#/frame',
    'group': {
        'centralizer': {'normalizer_index': 1, 'symbol': "2C_infh1'"},
        'hermann_mauguin': "-18'",
        'image': 'magnetic/C9h-C9#',
        'magnetic_type': 'III',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2C_infh1'"},
        'section_of': 'magnetic-double/2C9h-C9#',
        'symbol': 'C_9h(C_9)',
        'symmetry_number': 'rotation/C9h#/group/symmetry_number'
    },
    'invariants': 'magnetic/C9h-C9#/invariants',
    'orbifold': 'magnetic/C9h-C9#/orbifold',
    'representative': 'magnetic/C9h-C9#/representative',
    'schema': 'point-group-atlas/magnetic-double/section/1',
    'signs': 'magnetic/C9h-C9#/signs',
    'subgroup_lattice': {
        'lattice': 'magnetic/C9h-C9#/subgroup_lattice',
        'nodes': [
            'magnetic-double/2C9h-C9#/subgroup_lattice/nodes/0',
            'magnetic-double/2C9h-C9#/subgroup_lattice/nodes/2',
            'magnetic-double/2C9h-C9#/subgroup_lattice/nodes/4',
            'magnetic-double/2C9h-C9#/subgroup_lattice/nodes/7',
            'magnetic-double/2C9h-C9#/subgroup_lattice/nodes/9',
            'magnetic-double/2C9h-C9#/subgroup_lattice/nodes/12'
        ]
    }
}
