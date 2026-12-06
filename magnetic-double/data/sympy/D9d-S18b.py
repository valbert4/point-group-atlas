# D9d-S18b (D_9d(S_18)b): data/json/D9d-S18b.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'corepresentation_table': 'magnetic/D9d-S18#/corepresentation_table',
    'corepresentations': 'magnetic/D9d-S18#/corepresentations',
    'elements': {
        'count': 36,
        'lift_bits': [0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    },
    'frame': 'magnetic/D9d-S18#/frame',
    'group': {
        'centralizer': {'normalizer_index': 18, 'symbol': "2C_i1'"},
        'hermann_mauguin': "-9m'b",
        'image': 'magnetic/D9d-S18#',
        'magnetic_type': 'III',
        'normalizer': {'index': 4, 'symbol': "2D_9d1'"},
        'section_of': 'magnetic-double/2D9d-S18#',
        'symbol': 'D_9d(S_18)b',
        'symmetry_number': 'rotation/D9d#/group/symmetry_number'
    },
    'invariants': 'magnetic/D9d-S18#/invariants',
    'orbifold': 'magnetic/D9d-S18#/orbifold',
    'representative': 'magnetic/D9d-S18#/representative',
    'schema': 'point-group-atlas/magnetic-double/section/1',
    'signs': 'magnetic/D9d-S18#/signs',
    'subgroup_lattice': {
        'lattice': 'magnetic/D9d-S18#/subgroup_lattice',
        'nodes': [
            'magnetic-double/2D9d-S18#/subgroup_lattice/nodes/0',
            'magnetic-double/2D9d-S18#/subgroup_lattice/nodes/2',
            'magnetic-double/2D9d-S18#/subgroup_lattice/nodes/5',
            'magnetic-double/2D9d-S18#/subgroup_lattice/nodes/7',
            'magnetic-double/2D9d-S18#/subgroup_lattice/nodes/8',
            'magnetic-double/2D9d-S18#/subgroup_lattice/nodes/13',
            'magnetic-double/2D9d-S18#/subgroup_lattice/nodes/17',
            'magnetic-double/2D9d-S18#/subgroup_lattice/nodes/20',
            'magnetic-double/2D9d-S18#/subgroup_lattice/nodes/22',
            'magnetic-double/2D9d-S18#/subgroup_lattice/nodes/24',
            'magnetic-double/2D9d-S18#/subgroup_lattice/nodes/29',
            'magnetic-double/2D9d-S18#/subgroup_lattice/nodes/33',
            'magnetic-double/2D9d-S18#/subgroup_lattice/nodes/36',
            'magnetic-double/2D9d-S18#/subgroup_lattice/nodes/38',
            'magnetic-double/2D9d-S18#/subgroup_lattice/nodes/44'
        ]
    }
}
