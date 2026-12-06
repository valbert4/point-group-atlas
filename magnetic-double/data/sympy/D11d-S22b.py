# D11d-S22b (D_11d(S_22)b): data/json/D11d-S22b.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'corepresentation_table': 'magnetic/D11d-S22#/corepresentation_table',
    'corepresentations': 'magnetic/D11d-S22#/corepresentations',
    'elements': {
        'count': 44,
        'lift_bits': [0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    },
    'frame': 'magnetic/D11d-S22#/frame',
    'group': {
        'centralizer': {'normalizer_index': 22, 'symbol': "2C_i1'"},
        'hermann_mauguin': "-11m'b",
        'image': 'magnetic/D11d-S22#',
        'magnetic_type': 'III',
        'normalizer': {'index': 4, 'symbol': "2D_11d1'"},
        'section_of': 'magnetic-double/2D11d-S22#',
        'symbol': 'D_11d(S_22)b',
        'symmetry_number': 'rotation/D11d#/group/symmetry_number'
    },
    'invariants': 'magnetic/D11d-S22#/invariants',
    'orbifold': 'magnetic/D11d-S22#/orbifold',
    'representative': 'magnetic/D11d-S22#/representative',
    'schema': 'point-group-atlas/magnetic-double/section/1',
    'signs': 'magnetic/D11d-S22#/signs',
    'subgroup_lattice': {
        'lattice': 'magnetic/D11d-S22#/subgroup_lattice',
        'nodes': [
            'magnetic-double/2D11d-S22#/subgroup_lattice/nodes/0',
            'magnetic-double/2D11d-S22#/subgroup_lattice/nodes/2',
            'magnetic-double/2D11d-S22#/subgroup_lattice/nodes/5',
            'magnetic-double/2D11d-S22#/subgroup_lattice/nodes/6',
            'magnetic-double/2D11d-S22#/subgroup_lattice/nodes/12',
            'magnetic-double/2D11d-S22#/subgroup_lattice/nodes/16',
            'magnetic-double/2D11d-S22#/subgroup_lattice/nodes/18',
            'magnetic-double/2D11d-S22#/subgroup_lattice/nodes/21',
            'magnetic-double/2D11d-S22#/subgroup_lattice/nodes/22',
            'magnetic-double/2D11d-S22#/subgroup_lattice/nodes/28'
        ]
    }
}
