# D3d-S6b (D_3d(S_6)b): data/json/D3d-S6b.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'elements': {'count': 12, 'lift_bits': [0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0]},
    'group': {
        'centralizer': {'normalizer_index': 6, 'symbol': "2C_i1'"},
        'hermann_mauguin': "-3m'b",
        'image': 'magnetic/D3d-S6#',
        'magnetic_type': 'III',
        'normalizer': {'index': 4, 'symbol': "2D_3d1'"},
        'section_of': 'magnetic-double/2D3d-S6#',
        'symbol': 'D_3d(S_6)b'
    },
    'schema': 'point-group-atlas/magnetic-double/section/1'
}
