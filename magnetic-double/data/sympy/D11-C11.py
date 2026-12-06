# D11-C11 (D_11(C_11)): data/json/D11-C11.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'corepresentation_table': 'magnetic/D11-C11#/corepresentation_table',
    'corepresentations': 'magnetic/D11-C11#/corepresentations',
    'elements': {
        'count': 22,
        'lift_bits': [0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    },
    'frame': 'magnetic/D11-C11#/frame',
    'group': {
        'centralizer': {'normalizer_index': 22, 'symbol': "2C_i1'"},
        'hermann_mauguin': "112'",
        'image': 'magnetic/D11-C11#',
        'magnetic_type': 'III',
        'normalizer': {'index': 8, 'symbol': "2D_11d1'"},
        'section_of': 'magnetic-double/2D11-C11#',
        'symbol': 'D_11(C_11)',
        'symmetry_number': 'rotation/D11#/group/symmetry_number'
    },
    'invariants': 'magnetic/D11-C11#/invariants',
    'orbifold': 'magnetic/D11-C11#/orbifold',
    'representative': 'magnetic/D11-C11#/representative',
    'schema': 'point-group-atlas/magnetic-double/section/1',
    'signs': 'magnetic/D11-C11#/signs',
    'subgroup_lattice': {
        'lattice': 'magnetic/D11-C11#/subgroup_lattice',
        'nodes': [
            'magnetic-double/2D11-C11#/subgroup_lattice/nodes/0',
            'magnetic-double/2D11-C11#/subgroup_lattice/nodes/2',
            'magnetic-double/2D11-C11#/subgroup_lattice/nodes/5',
            'magnetic-double/2D11-C11#/subgroup_lattice/nodes/7'
        ]
    }
}
