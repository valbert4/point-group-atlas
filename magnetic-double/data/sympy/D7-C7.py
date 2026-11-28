# D7-C7 (D_7(C_7)): data/json/D7-C7.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'elements': {'count': 14, 'lift_bits': [0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0]},
    'group': {
        'centralizer': {'normalizer_index': 14, 'symbol': "2C_i1'"},
        'hermann_mauguin': "72'",
        'image': 'magnetic/D7-C7#',
        'magnetic_type': 'III',
        'normalizer': {'index': 8, 'symbol': "2D_7d1'"},
        'section_of': 'magnetic-double/2D7-C7#',
        'symbol': 'D_7(C_7)'
    },
    'schema': 'point-group-atlas/magnetic-double/section/1'
}
