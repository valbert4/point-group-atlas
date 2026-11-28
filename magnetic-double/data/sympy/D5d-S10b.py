# D5d-S10b (D_5d(S_10)b): data/json/D5d-S10b.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'elements': {
        'count': 20,
        'lift_bits': [0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1]
    },
    'group': {
        'centralizer': {'normalizer_index': 10, 'symbol': "2C_i1'"},
        'hermann_mauguin': "-5m'b",
        'image': 'magnetic/D5d-S10#',
        'magnetic_type': 'III',
        'normalizer': {'index': 4, 'symbol': "2D_5d1'"},
        'section_of': 'magnetic-double/2D5d-S10#',
        'symbol': 'D_5d(S_10)b'
    },
    'schema': 'point-group-atlas/magnetic-double/section/1'
}
