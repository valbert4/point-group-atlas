# C1h-C1 (C_1h(C_1)): data/json/C1h-C1.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'elements': {'count': 2, 'lift_bits': [0, 0]},
    'group': {
        'centralizer': {'normalizer_index': 1, 'symbol': "2C_infh1'"},
        'hermann_mauguin': "m'",
        'image': 'magnetic/C1h-C1#',
        'magnetic_type': 'III',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2C_infh1'"},
        'section_of': 'magnetic-double/2C1h-C1#',
        'symbol': 'C_1h(C_1)'
    },
    'schema': 'point-group-atlas/magnetic-double/section/1'
}
