# D3-C3 (D_3(C_3)): data/json/D3-C3.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'elements': {'count': 6, 'lift_bits': [0, 1, 1, 0, 0, 0]},
    'group': {
        'centralizer': {'normalizer_index': 6, 'symbol': "2C_i1'"},
        'hermann_mauguin': "32'",
        'image': 'magnetic/D3-C3#',
        'magnetic_type': 'III',
        'normalizer': {'index': 8, 'symbol': "2D_3d1'"},
        'section_of': 'magnetic-double/2D3-C3#',
        'symbol': 'D_3(C_3)'
    },
    'schema': 'point-group-atlas/magnetic-double/section/1'
}
