# D7d-S14b (D_7d(S_14)b): data/json/D7d-S14b.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'corepresentation_table': 'magnetic/D7d-S14#/corepresentation_table',
    'corepresentations': 'magnetic/D7d-S14#/corepresentations',
    'elements': {
        'count': 28,
        'lift_bits': [0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    },
    'frame': 'magnetic/D7d-S14#/frame',
    'group': {
        'centralizer': {'normalizer_index': 14, 'symbol': "2C_i1'"},
        'hermann_mauguin': "-7m'b",
        'image': 'magnetic/D7d-S14#',
        'magnetic_type': 'III',
        'normalizer': {'index': 4, 'symbol': "2D_7d1'"},
        'section_of': 'magnetic-double/2D7d-S14#',
        'symbol': 'D_7d(S_14)b',
        'symmetry_number': 'rotation/D7d#/group/symmetry_number'
    },
    'invariants': 'magnetic/D7d-S14#/invariants',
    'orbifold': 'magnetic/D7d-S14#/orbifold',
    'representative': 'magnetic/D7d-S14#/representative',
    'schema': 'point-group-atlas/magnetic-double/section/1',
    'signs': 'magnetic/D7d-S14#/signs',
    'subgroup_lattice': {
        'lattice': 'magnetic/D7d-S14#/subgroup_lattice',
        'nodes': [
            'magnetic-double/2D7d-S14#/subgroup_lattice/nodes/0',
            'magnetic-double/2D7d-S14#/subgroup_lattice/nodes/2',
            'magnetic-double/2D7d-S14#/subgroup_lattice/nodes/5',
            'magnetic-double/2D7d-S14#/subgroup_lattice/nodes/6',
            'magnetic-double/2D7d-S14#/subgroup_lattice/nodes/12',
            'magnetic-double/2D7d-S14#/subgroup_lattice/nodes/15',
            'magnetic-double/2D7d-S14#/subgroup_lattice/nodes/18',
            'magnetic-double/2D7d-S14#/subgroup_lattice/nodes/21',
            'magnetic-double/2D7d-S14#/subgroup_lattice/nodes/22',
            'magnetic-double/2D7d-S14#/subgroup_lattice/nodes/28'
        ]
    }
}
