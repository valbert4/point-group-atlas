# D1d-S2b (D_1d(S_2)b): data/json/D1d-S2b.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'elements': {'count': 4, 'lift_bits': [0, 0, 1, 1]},
    'group': {
        'centralizer': {'normalizer_index': 1, 'symbol': "2C_infh1'"},
        'hermann_mauguin': "2'/m'b",
        'image': 'magnetic/D1d-S2#',
        'magnetic_type': 'III',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2C_infh1'"},
        'section_of': 'magnetic-double/2D1d-S2#',
        'symbol': 'D_1d(S_2)b'
    },
    'schema': 'point-group-atlas/magnetic-double/section/1'
}
