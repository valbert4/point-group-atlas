# C3v-C3 (C_3v(C_3)): data/json/C3v-C3.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'corepresentation_table': 'magnetic/C3v-C3#/corepresentation_table',
    'corepresentations': 'magnetic/C3v-C3#/corepresentations',
    'elements': {'count': 6, 'lift_bits': [0, 1, 1, 0, 0, 0]},
    'frame': 'magnetic/C3v-C3#/frame',
    'group': {
        'centralizer': {'normalizer_index': 6, 'symbol': "2C_i1'"},
        'hermann_mauguin': "3m'",
        'image': 'magnetic/C3v-C3#',
        'magnetic_type': 'III',
        'normalizer': {'index': 8, 'symbol': "2D_3d1'"},
        'section_of': 'magnetic-double/2C3v-C3#',
        'symbol': 'C_3v(C_3)',
        'symmetry_number': 'rotation/C3v#/group/symmetry_number'
    },
    'invariants': 'magnetic/C3v-C3#/invariants',
    'orbifold': 'magnetic/C3v-C3#/orbifold',
    'representative': 'magnetic/C3v-C3#/representative',
    'schema': 'point-group-atlas/magnetic-double/section/1',
    'signs': 'magnetic/C3v-C3#/signs',
    'subgroup_lattice': {
        'lattice': 'magnetic/C3v-C3#/subgroup_lattice',
        'nodes': [
            'magnetic-double/2C3v-C3#/subgroup_lattice/nodes/0',
            'magnetic-double/2C3v-C3#/subgroup_lattice/nodes/2',
            'magnetic-double/2C3v-C3#/subgroup_lattice/nodes/4',
            'magnetic-double/2C3v-C3#/subgroup_lattice/nodes/7'
        ]
    }
}
