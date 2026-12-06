# C7v-C7 (C_7v(C_7)): data/json/C7v-C7.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'corepresentation_table': 'magnetic/C7v-C7#/corepresentation_table',
    'corepresentations': 'magnetic/C7v-C7#/corepresentations',
    'elements': {'count': 14, 'lift_bits': [0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0]},
    'frame': 'magnetic/C7v-C7#/frame',
    'group': {
        'centralizer': {'normalizer_index': 14, 'symbol': "2C_i1'"},
        'hermann_mauguin': "7m'",
        'image': 'magnetic/C7v-C7#',
        'magnetic_type': 'III',
        'normalizer': {'index': 8, 'symbol': "2D_7d1'"},
        'section_of': 'magnetic-double/2C7v-C7#',
        'symbol': 'C_7v(C_7)',
        'symmetry_number': 'rotation/C7v#/group/symmetry_number'
    },
    'invariants': 'magnetic/C7v-C7#/invariants',
    'orbifold': 'magnetic/C7v-C7#/orbifold',
    'representative': 'magnetic/C7v-C7#/representative',
    'schema': 'point-group-atlas/magnetic-double/section/1',
    'signs': 'magnetic/C7v-C7#/signs',
    'subgroup_lattice': {
        'lattice': 'magnetic/C7v-C7#/subgroup_lattice',
        'nodes': [
            'magnetic-double/2C7v-C7#/subgroup_lattice/nodes/0',
            'magnetic-double/2C7v-C7#/subgroup_lattice/nodes/2',
            'magnetic-double/2C7v-C7#/subgroup_lattice/nodes/5',
            'magnetic-double/2C7v-C7#/subgroup_lattice/nodes/7'
        ]
    }
}
