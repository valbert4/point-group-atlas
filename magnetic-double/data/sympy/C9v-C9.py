# C9v-C9 (C_9v(C_9)): data/json/C9v-C9.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'corepresentation_table': 'magnetic/C9v-C9#/corepresentation_table',
    'corepresentations': 'magnetic/C9v-C9#/corepresentations',
    'elements': {
        'count': 18,
        'lift_bits': [0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    },
    'frame': 'magnetic/C9v-C9#/frame',
    'group': {
        'centralizer': {'normalizer_index': 18, 'symbol': "2C_i1'"},
        'hermann_mauguin': "9m'",
        'image': 'magnetic/C9v-C9#',
        'magnetic_type': 'III',
        'normalizer': {'index': 8, 'symbol': "2D_9d1'"},
        'section_of': 'magnetic-double/2C9v-C9#',
        'symbol': 'C_9v(C_9)',
        'symmetry_number': 'rotation/C9v#/group/symmetry_number'
    },
    'invariants': 'magnetic/C9v-C9#/invariants',
    'orbifold': 'magnetic/C9v-C9#/orbifold',
    'representative': 'magnetic/C9v-C9#/representative',
    'schema': 'point-group-atlas/magnetic-double/section/1',
    'signs': 'magnetic/C9v-C9#/signs',
    'subgroup_lattice': {
        'lattice': 'magnetic/C9v-C9#/subgroup_lattice',
        'nodes': [
            'magnetic-double/2C9v-C9#/subgroup_lattice/nodes/0',
            'magnetic-double/2C9v-C9#/subgroup_lattice/nodes/2',
            'magnetic-double/2C9v-C9#/subgroup_lattice/nodes/4',
            'magnetic-double/2C9v-C9#/subgroup_lattice/nodes/7',
            'magnetic-double/2C9v-C9#/subgroup_lattice/nodes/9',
            'magnetic-double/2C9v-C9#/subgroup_lattice/nodes/12'
        ]
    }
}
