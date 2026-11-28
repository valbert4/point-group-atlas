# D11d-S22b (D_11d(S_22)b): data/json/D11d-S22b.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'elements': {
        'count': 44,
        'lift_bits': [0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    },
    'group': {
        'centralizer': {'normalizer_index': 22, 'symbol': "2C_i1'"},
        'hermann_mauguin': "-11m'b",
        'image': 'magnetic/D11d-S22#',
        'magnetic_type': 'III',
        'normalizer': {'index': 4, 'symbol': "2D_11d1'"},
        'section_of': 'magnetic-double/2D11d-S22#',
        'symbol': 'D_11d(S_22)b'
    },
    'schema': 'point-group-atlas/magnetic-double/section/1'
}
