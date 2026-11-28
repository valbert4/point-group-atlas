# C2h-S2b (C_2h(S_2)b): data/json/C2h-S2b.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'elements': {'count': 4, 'lift_bits': [0, 0, 1, 1]},
    'group': {
        'centralizer': {'normalizer_index': 1, 'symbol': "2C_infh1'"},
        'hermann_mauguin': "2'/m'b",
        'image': 'magnetic/C2h-S2#',
        'magnetic_type': 'III',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2C_infh1'"},
        'section_of': 'magnetic-double/2C2h-S2#',
        'symbol': 'C_2h(S_2)b'
    },
    'schema': 'point-group-atlas/magnetic-double/section/1'
}
