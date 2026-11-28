# C5v-C5 (C_5v(C_5)): data/json/C5v-C5.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'elements': {'count': 10, 'lift_bits': [0, 1, 1, 0, 0, 0, 0, 0, 0, 0]},
    'group': {
        'centralizer': {'normalizer_index': 10, 'symbol': "2C_i1'"},
        'hermann_mauguin': "5m'",
        'image': 'magnetic/C5v-C5#',
        'magnetic_type': 'III',
        'normalizer': {'index': 8, 'symbol': "2D_5d1'"},
        'section_of': 'magnetic-double/2C5v-C5#',
        'symbol': 'C_5v(C_5)'
    },
    'schema': 'point-group-atlas/magnetic-double/section/1'
}
