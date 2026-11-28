# D9d-S18b (D_9d(S_18)b): data/json/D9d-S18b.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'elements': {
        'count': 36,
        'lift_bits': [0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    },
    'group': {
        'centralizer': {'normalizer_index': 18, 'symbol': "2C_i1'"},
        'hermann_mauguin': "-9m'b",
        'image': 'magnetic/D9d-S18#',
        'magnetic_type': 'III',
        'normalizer': {'index': 4, 'symbol': "2D_9d1'"},
        'section_of': 'magnetic-double/2D9d-S18#',
        'symbol': 'D_9d(S_18)b'
    },
    'schema': 'point-group-atlas/magnetic-double/section/1'
}
