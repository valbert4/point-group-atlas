# D5d-S10b (D_5d(S_10)b): data/json/D5d-S10b.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'corepresentation_table': 'magnetic/D5d-S10#/corepresentation_table',
    'corepresentations': 'magnetic/D5d-S10#/corepresentations',
    'elements': {
        'count': 20,
        'lift_bits': [0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1]
    },
    'frame': 'magnetic/D5d-S10#/frame',
    'group': {
        'centralizer': {'normalizer_index': 10, 'symbol': "2C_i1'"},
        'hermann_mauguin': "-5m'b",
        'image': 'magnetic/D5d-S10#',
        'magnetic_type': 'III',
        'normalizer': {'index': 4, 'symbol': "2D_5d1'"},
        'section_of': 'magnetic-double/2D5d-S10#',
        'symbol': 'D_5d(S_10)b',
        'symmetry_number': 'rotation/D5d#/group/symmetry_number'
    },
    'invariants': 'magnetic/D5d-S10#/invariants',
    'orbifold': 'magnetic/D5d-S10#/orbifold',
    'representative': 'magnetic/D5d-S10#/representative',
    'schema': 'point-group-atlas/magnetic-double/section/1',
    'signs': 'magnetic/D5d-S10#/signs',
    'subgroup_lattice': {
        'lattice': 'magnetic/D5d-S10#/subgroup_lattice',
        'nodes': [
            'magnetic-double/2D5d-S10#/subgroup_lattice/nodes/0',
            'magnetic-double/2D5d-S10#/subgroup_lattice/nodes/2',
            'magnetic-double/2D5d-S10#/subgroup_lattice/nodes/5',
            'magnetic-double/2D5d-S10#/subgroup_lattice/nodes/7',
            'magnetic-double/2D5d-S10#/subgroup_lattice/nodes/12',
            'magnetic-double/2D5d-S10#/subgroup_lattice/nodes/15',
            'magnetic-double/2D5d-S10#/subgroup_lattice/nodes/18',
            'magnetic-double/2D5d-S10#/subgroup_lattice/nodes/21',
            'magnetic-double/2D5d-S10#/subgroup_lattice/nodes/23',
            'magnetic-double/2D5d-S10#/subgroup_lattice/nodes/28'
        ]
    }
}
