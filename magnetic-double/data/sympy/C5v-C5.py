# C5v-C5 (C_5v(C_5)): data/json/C5v-C5.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'corepresentation_table': 'magnetic/C5v-C5#/corepresentation_table',
    'corepresentations': 'magnetic/C5v-C5#/corepresentations',
    'elements': {'count': 10, 'lift_bits': [0, 1, 1, 0, 0, 0, 0, 0, 0, 0]},
    'frame': 'magnetic/C5v-C5#/frame',
    'group': {
        'centralizer': {'normalizer_index': 10, 'symbol': "2C_i1'"},
        'hermann_mauguin': "5m'",
        'image': 'magnetic/C5v-C5#',
        'magnetic_type': 'III',
        'normalizer': {'index': 8, 'symbol': "2D_5d1'"},
        'section_of': 'magnetic-double/2C5v-C5#',
        'symbol': 'C_5v(C_5)',
        'symmetry_number': 'rotation/C5v#/group/symmetry_number'
    },
    'invariants': 'magnetic/C5v-C5#/invariants',
    'orbifold': 'magnetic/C5v-C5#/orbifold',
    'representative': 'magnetic/C5v-C5#/representative',
    'schema': 'point-group-atlas/magnetic-double/section/1',
    'signs': 'magnetic/C5v-C5#/signs',
    'subgroup_lattice': {
        'lattice': 'magnetic/C5v-C5#/subgroup_lattice',
        'nodes': [
            'magnetic-double/2C5v-C5#/subgroup_lattice/nodes/0',
            'magnetic-double/2C5v-C5#/subgroup_lattice/nodes/2',
            'magnetic-double/2C5v-C5#/subgroup_lattice/nodes/5',
            'magnetic-double/2C5v-C5#/subgroup_lattice/nodes/7'
        ]
    }
}
