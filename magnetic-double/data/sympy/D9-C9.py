# D9-C9 (D_9(C_9)): data/json/D9-C9.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'elements': {
        'count': 18,
        'lift_bits': [0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    },
    'group': {
        'centralizer': {'normalizer_index': 18, 'symbol': "2C_i1'"},
        'hermann_mauguin': "92'",
        'image': 'magnetic/D9-C9#',
        'magnetic_type': 'III',
        'normalizer': {'index': 8, 'symbol': "2D_9d1'"},
        'section_of': 'magnetic-double/2D9-C9#',
        'symbol': 'D_9(C_9)'
    },
    'schema': 'point-group-atlas/magnetic-double/section/1'
}
