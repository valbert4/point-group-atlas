# C10h-S10 (C_10h(S_10)): data/json/C10h-S10.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'corepresentation_table': 'magnetic/C10h-S10#/corepresentation_table',
    'corepresentations': 'magnetic/C10h-S10#/corepresentations',
    'elements': {
        'count': 20,
        'lift_bits': [0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 1, 1, 0]
    },
    'frame': 'magnetic/C10h-S10#/frame',
    'group': {
        'centralizer': {'normalizer_index': 1, 'symbol': "2C_infh1'"},
        'hermann_mauguin': "10'/m'",
        'image': 'magnetic/C10h-S10#',
        'magnetic_type': 'III',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2C_infh1'"},
        'section_of': 'magnetic-double/2C10h-S10#',
        'symbol': 'C_10h(S_10)',
        'symmetry_number': 'rotation/C10h#/group/symmetry_number'
    },
    'invariants': 'magnetic/C10h-S10#/invariants',
    'orbifold': 'magnetic/C10h-S10#/orbifold',
    'representative': 'magnetic/C10h-S10#/representative',
    'schema': 'point-group-atlas/magnetic-double/section/1',
    'signs': 'magnetic/C10h-S10#/signs',
    'subgroup_lattice': {
        'lattice': 'magnetic/C10h-S10#/subgroup_lattice',
        'nodes': [
            'magnetic-double/2C10h-S10#/subgroup_lattice/nodes/0',
            'magnetic-double/2C10h-S10#/subgroup_lattice/nodes/2',
            'magnetic-double/2C10h-S10#/subgroup_lattice/nodes/4',
            'magnetic-double/2C10h-S10#/subgroup_lattice/nodes/6',
            'magnetic-double/2C10h-S10#/subgroup_lattice/nodes/11',
            'magnetic-double/2C10h-S10#/subgroup_lattice/nodes/15',
            'magnetic-double/2C10h-S10#/subgroup_lattice/nodes/18',
            'magnetic-double/2C10h-S10#/subgroup_lattice/nodes/20',
            'magnetic-double/2C10h-S10#/subgroup_lattice/nodes/22',
            'magnetic-double/2C10h-S10#/subgroup_lattice/nodes/27'
        ]
    }
}
