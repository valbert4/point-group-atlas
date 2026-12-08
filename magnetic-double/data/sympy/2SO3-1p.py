# 2SO3-1p (SU(2)1'): data/json/2SO3-1p.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_components': [
        {
            'component': 'Cphi',
            'inverse': {'component': 'Cphi', 't_multiplier': -1, 't_offset': [1, 1]},
            'square': {'component': 'Cphi', 't_multiplier': 2, 't_offset': [1, 1]}
        }
    ],
    'class_space': 'double/SU2#/character_functions/class_space',
    'clebsch_gordan': {
        'corepresentations': ['D', 'Dhalf'],
        'group': "SU(2)1'",
        'kind': 'table',
        'products': [
            {
                'a': 'D^(0)',
                'b': 'D^(1/2)',
                'couplings': [{'c': 'D^(1/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/0'
            },
            {
                'a': 'D^(0)',
                'b': 'D^(3/2)',
                'couplings': [{'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/0'
            },
            {
                'a': 'D^(0)',
                'b': 'D^(5/2)',
                'couplings': [{'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/0'
            },
            {
                'a': 'D^(0)',
                'b': 'D^(7/2)',
                'couplings': [{'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/0'
            },
            {
                'a': 'D^(0)',
                'b': 'D^(9/2)',
                'couplings': [{'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/0'
            },
            {
                'a': 'D^(0)',
                'b': 'D^(11/2)',
                'couplings': [{'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}],
                'product': 5,
                'table': 'double/SU2#/clebsch_gordan/files/0'
            },
            {
                'a': 'D^(0)',
                'b': 'D^(13/2)',
                'couplings': [{'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}],
                'product': 6,
                'table': 'double/SU2#/clebsch_gordan/files/0'
            },
            {
                'a': 'D^(0)',
                'b': 'D^(15/2)',
                'couplings': [{'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}],
                'product': 7,
                'table': 'double/SU2#/clebsch_gordan/files/0'
            },
            {
                'a': 'D^(0)',
                'b': 'D^(17/2)',
                'couplings': [{'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}],
                'product': 8,
                'table': 'double/SU2#/clebsch_gordan/files/0'
            },
            {
                'a': 'D^(0)',
                'b': 'D^(19/2)',
                'couplings': [{'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}],
                'product': 9,
                'table': 'double/SU2#/clebsch_gordan/files/0'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(1/2)',
                'couplings': [
                    {'c': 'D^(0)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(1)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(1)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(3/2)',
                'couplings': [
                    {'c': 'D^(1)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(2)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(5/2)',
                'couplings': [
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(3)',
                'couplings': [
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 5,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(7/2)',
                'couplings': [
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 6,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(4)',
                'couplings': [
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 7,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(9/2)',
                'couplings': [
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 8,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(5)',
                'couplings': [
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 9,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(11/2)',
                'couplings': [
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 10,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(6)',
                'couplings': [
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 11,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(13/2)',
                'couplings': [
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 12,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(7)',
                'couplings': [
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 13,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 14,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(8)',
                'couplings': [
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 15,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(17/2)',
                'couplings': [
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 16,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(9)',
                'couplings': [
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 17,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 18,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(10)',
                'couplings': [
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 19,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1)',
                'b': 'D^(3/2)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/2'
            },
            {
                'a': 'D^(1)',
                'b': 'D^(5/2)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/2'
            },
            {
                'a': 'D^(1)',
                'b': 'D^(7/2)',
                'couplings': [
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/2'
            },
            {
                'a': 'D^(1)',
                'b': 'D^(9/2)',
                'couplings': [
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/2'
            },
            {
                'a': 'D^(1)',
                'b': 'D^(11/2)',
                'couplings': [
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/2'
            },
            {
                'a': 'D^(1)',
                'b': 'D^(13/2)',
                'couplings': [
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 5,
                'table': 'double/SU2#/clebsch_gordan/files/2'
            },
            {
                'a': 'D^(1)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 6,
                'table': 'double/SU2#/clebsch_gordan/files/2'
            },
            {
                'a': 'D^(1)',
                'b': 'D^(17/2)',
                'couplings': [
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 7,
                'table': 'double/SU2#/clebsch_gordan/files/2'
            },
            {
                'a': 'D^(1)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 8,
                'table': 'double/SU2#/clebsch_gordan/files/2'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(3/2)',
                'couplings': [
                    {'c': 'D^(0)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(1)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(2)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(5/2)',
                'couplings': [
                    {'c': 'D^(1)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(3)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(7/2)',
                'couplings': [
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(4)',
                'couplings': [
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 5,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(9/2)',
                'couplings': [
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 6,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(5)',
                'couplings': [
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 7,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(11/2)',
                'couplings': [
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 8,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(6)',
                'couplings': [
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 9,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(13/2)',
                'couplings': [
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 10,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(7)',
                'couplings': [
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 11,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 12,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(8)',
                'couplings': [
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 13,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(17/2)',
                'couplings': [
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 14,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(9)',
                'couplings': [
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 15,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 16,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(10)',
                'couplings': [
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 17,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(2)',
                'b': 'D^(5/2)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/4'
            },
            {
                'a': 'D^(2)',
                'b': 'D^(7/2)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/4'
            },
            {
                'a': 'D^(2)',
                'b': 'D^(9/2)',
                'couplings': [
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/4'
            },
            {
                'a': 'D^(2)',
                'b': 'D^(11/2)',
                'couplings': [
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/4'
            },
            {
                'a': 'D^(2)',
                'b': 'D^(13/2)',
                'couplings': [
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/4'
            },
            {
                'a': 'D^(2)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 5,
                'table': 'double/SU2#/clebsch_gordan/files/4'
            },
            {
                'a': 'D^(2)',
                'b': 'D^(17/2)',
                'couplings': [
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 6,
                'table': 'double/SU2#/clebsch_gordan/files/4'
            },
            {
                'a': 'D^(2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 7,
                'table': 'double/SU2#/clebsch_gordan/files/4'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(5/2)',
                'couplings': [
                    {'c': 'D^(0)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(1)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(3)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(7/2)',
                'couplings': [
                    {'c': 'D^(1)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(4)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(9/2)',
                'couplings': [
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(5)',
                'couplings': [
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 5,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(11/2)',
                'couplings': [
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 6,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(6)',
                'couplings': [
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 7,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(13/2)',
                'couplings': [
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 8,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(7)',
                'couplings': [
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 9,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 10,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(8)',
                'couplings': [
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 11,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(17/2)',
                'couplings': [
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 12,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(9)',
                'couplings': [
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 13,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 14,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(10)',
                'couplings': [
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 15,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(3)',
                'b': 'D^(7/2)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/6'
            },
            {
                'a': 'D^(3)',
                'b': 'D^(9/2)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/6'
            },
            {
                'a': 'D^(3)',
                'b': 'D^(11/2)',
                'couplings': [
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/6'
            },
            {
                'a': 'D^(3)',
                'b': 'D^(13/2)',
                'couplings': [
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/6'
            },
            {
                'a': 'D^(3)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/6'
            },
            {
                'a': 'D^(3)',
                'b': 'D^(17/2)',
                'couplings': [
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 5,
                'table': 'double/SU2#/clebsch_gordan/files/6'
            },
            {
                'a': 'D^(3)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 6,
                'table': 'double/SU2#/clebsch_gordan/files/6'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(7/2)',
                'couplings': [
                    {'c': 'D^(0)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(1)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(4)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(9/2)',
                'couplings': [
                    {'c': 'D^(1)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(5)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(11/2)',
                'couplings': [
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(6)',
                'couplings': [
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 5,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(13/2)',
                'couplings': [
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 6,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(7)',
                'couplings': [
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 7,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 8,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(8)',
                'couplings': [
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 9,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(17/2)',
                'couplings': [
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 10,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(9)',
                'couplings': [
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 11,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 12,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(10)',
                'couplings': [
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 13,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(4)',
                'b': 'D^(9/2)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/8'
            },
            {
                'a': 'D^(4)',
                'b': 'D^(11/2)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/8'
            },
            {
                'a': 'D^(4)',
                'b': 'D^(13/2)',
                'couplings': [
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/8'
            },
            {
                'a': 'D^(4)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/8'
            },
            {
                'a': 'D^(4)',
                'b': 'D^(17/2)',
                'couplings': [
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/8'
            },
            {
                'a': 'D^(4)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 5,
                'table': 'double/SU2#/clebsch_gordan/files/8'
            },
            {
                'a': 'D^(9/2)',
                'b': 'D^(9/2)',
                'couplings': [
                    {'c': 'D^(0)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(1)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/9'
            },
            {
                'a': 'D^(9/2)',
                'b': 'D^(5)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/9'
            },
            {
                'a': 'D^(9/2)',
                'b': 'D^(11/2)',
                'couplings': [
                    {'c': 'D^(1)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/9'
            },
            {
                'a': 'D^(9/2)',
                'b': 'D^(6)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/9'
            },
            {
                'a': 'D^(9/2)',
                'b': 'D^(13/2)',
                'couplings': [
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/9'
            },
            {
                'a': 'D^(9/2)',
                'b': 'D^(7)',
                'couplings': [
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 5,
                'table': 'double/SU2#/clebsch_gordan/files/9'
            },
            {
                'a': 'D^(9/2)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 6,
                'table': 'double/SU2#/clebsch_gordan/files/9'
            },
            {
                'a': 'D^(9/2)',
                'b': 'D^(8)',
                'couplings': [
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 7,
                'table': 'double/SU2#/clebsch_gordan/files/9'
            },
            {
                'a': 'D^(9/2)',
                'b': 'D^(17/2)',
                'couplings': [
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 8,
                'table': 'double/SU2#/clebsch_gordan/files/9'
            },
            {
                'a': 'D^(9/2)',
                'b': 'D^(9)',
                'couplings': [
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 9,
                'table': 'double/SU2#/clebsch_gordan/files/9'
            },
            {
                'a': 'D^(9/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 10,
                'table': 'double/SU2#/clebsch_gordan/files/9'
            },
            {
                'a': 'D^(9/2)',
                'b': 'D^(10)',
                'couplings': [
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 11,
                'table': 'double/SU2#/clebsch_gordan/files/9'
            },
            {
                'a': 'D^(5)',
                'b': 'D^(11/2)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/10'
            },
            {
                'a': 'D^(5)',
                'b': 'D^(13/2)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/10'
            },
            {
                'a': 'D^(5)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/10'
            },
            {
                'a': 'D^(5)',
                'b': 'D^(17/2)',
                'couplings': [
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/10'
            },
            {
                'a': 'D^(5)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/10'
            },
            {
                'a': 'D^(11/2)',
                'b': 'D^(11/2)',
                'couplings': [
                    {'c': 'D^(0)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(1)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/11'
            },
            {
                'a': 'D^(11/2)',
                'b': 'D^(6)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/11'
            },
            {
                'a': 'D^(11/2)',
                'b': 'D^(13/2)',
                'couplings': [
                    {'c': 'D^(1)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/11'
            },
            {
                'a': 'D^(11/2)',
                'b': 'D^(7)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/11'
            },
            {
                'a': 'D^(11/2)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/11'
            },
            {
                'a': 'D^(11/2)',
                'b': 'D^(8)',
                'couplings': [
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 5,
                'table': 'double/SU2#/clebsch_gordan/files/11'
            },
            {
                'a': 'D^(11/2)',
                'b': 'D^(17/2)',
                'couplings': [
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 6,
                'table': 'double/SU2#/clebsch_gordan/files/11'
            },
            {
                'a': 'D^(11/2)',
                'b': 'D^(9)',
                'couplings': [
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 7,
                'table': 'double/SU2#/clebsch_gordan/files/11'
            },
            {
                'a': 'D^(11/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 8,
                'table': 'double/SU2#/clebsch_gordan/files/11'
            },
            {
                'a': 'D^(11/2)',
                'b': 'D^(10)',
                'couplings': [
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(31/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 9,
                'table': 'double/SU2#/clebsch_gordan/files/11'
            },
            {
                'a': 'D^(6)',
                'b': 'D^(13/2)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/12'
            },
            {
                'a': 'D^(6)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/12'
            },
            {
                'a': 'D^(6)',
                'b': 'D^(17/2)',
                'couplings': [
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/12'
            },
            {
                'a': 'D^(6)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(31/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/12'
            },
            {
                'a': 'D^(13/2)',
                'b': 'D^(13/2)',
                'couplings': [
                    {'c': 'D^(0)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(1)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/13'
            },
            {
                'a': 'D^(13/2)',
                'b': 'D^(7)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/13'
            },
            {
                'a': 'D^(13/2)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(1)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/13'
            },
            {
                'a': 'D^(13/2)',
                'b': 'D^(8)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/13'
            },
            {
                'a': 'D^(13/2)',
                'b': 'D^(17/2)',
                'couplings': [
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/13'
            },
            {
                'a': 'D^(13/2)',
                'b': 'D^(9)',
                'couplings': [
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(31/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 5,
                'table': 'double/SU2#/clebsch_gordan/files/13'
            },
            {
                'a': 'D^(13/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(16)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 6,
                'table': 'double/SU2#/clebsch_gordan/files/13'
            },
            {
                'a': 'D^(13/2)',
                'b': 'D^(10)',
                'couplings': [
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(31/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(33/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 7,
                'table': 'double/SU2#/clebsch_gordan/files/13'
            },
            {
                'a': 'D^(7)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/14'
            },
            {
                'a': 'D^(7)',
                'b': 'D^(17/2)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(31/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/14'
            },
            {
                'a': 'D^(7)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(31/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(33/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/14'
            },
            {
                'a': 'D^(15/2)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(0)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(1)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/15'
            },
            {
                'a': 'D^(15/2)',
                'b': 'D^(8)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(31/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/15'
            },
            {
                'a': 'D^(15/2)',
                'b': 'D^(17/2)',
                'couplings': [
                    {'c': 'D^(1)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(16)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/15'
            },
            {
                'a': 'D^(15/2)',
                'b': 'D^(9)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(31/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(33/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/15'
            },
            {
                'a': 'D^(15/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(16)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/15'
            },
            {
                'a': 'D^(15/2)',
                'b': 'D^(10)',
                'couplings': [
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(31/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(33/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(35/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 5,
                'table': 'double/SU2#/clebsch_gordan/files/15'
            },
            {
                'a': 'D^(8)',
                'b': 'D^(17/2)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(31/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(33/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/16'
            },
            {
                'a': 'D^(8)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(31/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(33/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(35/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/16'
            },
            {
                'a': 'D^(17/2)',
                'b': 'D^(17/2)',
                'couplings': [
                    {'c': 'D^(0)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(1)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(16)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/17'
            },
            {
                'a': 'D^(17/2)',
                'b': 'D^(9)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(31/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(33/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(35/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/17'
            },
            {
                'a': 'D^(17/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(1)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(16)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(18)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/17'
            },
            {
                'a': 'D^(17/2)',
                'b': 'D^(10)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(31/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(33/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(35/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(37/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/17'
            },
            {
                'a': 'D^(9)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(31/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(33/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(35/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(37/2)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/18'
            },
            {
                'a': 'D^(19/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(0)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(1)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(16)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'},
                    {'c': 'D^(18)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19)', 'kappa': 1, 'phase': 'i', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/19'
            },
            {
                'a': 'D^(19/2)',
                'b': 'D^(10)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(31/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(33/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(35/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(37/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(39/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/19'
            }
        ],
        'rules': [
            "D^(J1) (x) D^(j2) = sum_{j=|J1-j2|}^{J1+j2} D^(j) and D^(j1) (x) D^(j2) = sum_{J=|j1-j2|}^{j1+j2} D^(J), each once; the table lists the blocks of volume II's SU(2) table with a spinor factor, j1 <= j2 <= 10, in its order (the field clebsch_gordan of volume II's record SU2, one file per 2j1)",
            "every coupling is volume II's Condon-Shortley block C with the phase 1 when the integer J among j1, j2 and j is even and i when it is odd: <j1 -m1 j2 -m2 | j -M> = (-1)^(j1+j2-j) <j1 m1 j2 m2 | j M> gives (N1 (x) N2) C = (-1)^J C N, N = (-1)^(j+m) on the spinor kets (U_Theta, CONVENTIONS.md 41.1) and (-1)^m on the vector kets, in the row of m and the column of -m"
        ],
        'twoJ_max_tabulated': 20
    },
    'corepresentation_table': {
        'characters': [
            {
                'Cphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {
                                'coefficient': 2,
                                'constant': 0,
                                'index_symbol': 'm',
                                'sum': {
                                    'from': {'coefficient': -1, 'constant': 0, 'index_symbol': 'j'},
                                    'symbol': 'm',
                                    'to': {'coefficient': 1, 'constant': 0, 'index_symbol': 'j'}
                                }
                            },
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'psi'
                }
            }
        ],
        'classes': [{'component': 'Cphi', 't0': [0, 1], 't1': [1, 1]}],
        'rows': [['Dhalf']]
    },
    'corepresentations': [
        {
            'N': {'antidiag': '(-1)^(j+m), m = j, ..., -j', 'form': 'anti-diagonal'},
            'case': 'a',
            'family': 'Dhalf',
            'index': 'j'
        }
    ],
    'domain': 'continuous',
    'fusion': {
        'condition_grammar': ['always'],
        'corepresentations': ['D', 'Dhalf'],
        'index_grammar': ['J1', 'j1', 'j2', 'J', 'j', 'K', '|J1-j2|', 'J1+j2', '|j1-j2|', 'j1+j2', '0', '1', '2j', '2j-1'],
        'index_symbols': {'a': 'J1 or j1', 'b': 'j2', 'square': 'j'},
        'kind': 'family-law',
        'rules': [
            {
                'a': {'corepresentation': 'D', 'index': 'J1'},
                'b': {'corepresentation': 'Dhalf', 'index': 'j2'},
                'condition': 'always',
                'terms': [
                    {
                        'corepresentation': 'Dhalf',
                        'index_range': {'from': '|J1-j2|', 'step': 1, 'symbol': 'j', 'to': 'J1+j2'},
                        'multiplicity': 1
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Dhalf', 'index': 'j1'},
                'b': {'corepresentation': 'Dhalf', 'index': 'j2'},
                'condition': 'always',
                'terms': [
                    {
                        'corepresentation': 'D',
                        'index_range': {'from': '|j1-j2|', 'step': 1, 'symbol': 'J', 'to': 'j1+j2'},
                        'multiplicity': 1
                    }
                ]
            }
        ]
    },
    'group': {
        'G': 'double/SU2#',
        'abstract_type': 'SU(2) o Z_4',
        'alternative_names': [{'source': None, 'symbol': "2SO(3)1'"}],
        'centralizer': {
            'normalizer_index': {'reason': 'continuous-group', 'value': None},
            'symbol': "2C_i1'"
        },
        'cover_of': 'magnetic/SO3-1p#',
        'gap_smallgroup_id': 'double/SU2#/group/gap_smallgroup_id',
        'hermann_mauguin': "^dinfinf1'",
        'magnetic_type': 'II',
        'normalizer': {'index': 2, 'symbol': "Pin^-(3)1'"},
        'symbol': "SU(2)1'",
        'symmetry_number': 'rotation/SO3#/group/symmetry_number'
    },
    'invariants': {
        'binary': {'generators': [], 'ring': 'double/SU2#/invariants/binary'},
        'molien': 'double/SU2#/invariants/molien',
        'two_vectors': 'magnetic/SO3-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/SO3-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'condition_grammar': ['always', 'K even', 'K odd', 'K <= 2j', 'K > 2j'],
        'families': [
            {
                'case': 'a',
                'family': 'Dhalf',
                'from': '1/2',
                'index': 'j',
                'kramers': True,
                'rules': {
                    'electric': [
                        {'condition': 'K even, K <= 2j', 'count': 1},
                        {'condition': 'K even, K > 2j', 'count': 0},
                        {'condition': 'K odd', 'count': 0}
                    ],
                    'electric-toroidal': [
                        {'condition': 'K even, K <= 2j', 'count': 1},
                        {'condition': 'K even, K > 2j', 'count': 0},
                        {'condition': 'K odd', 'count': 0}
                    ],
                    'magnetic': [
                        {'condition': 'K even', 'count': 0},
                        {'condition': 'K odd, K <= 2j', 'count': 1},
                        {'condition': 'K odd, K > 2j', 'count': 0}
                    ],
                    'magnetic-toroidal': [
                        {'condition': 'K even', 'count': 0},
                        {'condition': 'K odd, K <= 2j', 'count': 1},
                        {'condition': 'K odd, K > 2j', 'count': 0}
                    ]
                }
            }
        ],
        'file': 'data/level_couplings/2SO3-1p.json.gz',
        'levels': [
            {
                'alias': 'J = 1/2',
                'case': 'a',
                'dimension': 2,
                'index': '1/2',
                'kramers': True,
                'level': 'Dhalf',
                'operators': {
                    'even': [{'corepresentation': 'D', 'index': '0', 'multiplicity': 1}],
                    'odd': [{'corepresentation': 'D', 'index': '1', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 0, 0]},
                    'electric-toroidal': {'count': [1, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 1, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': [1]},
                    'magnetic': {'denominator': [], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': [0, 1]}
                }
            },
            {
                'alias': 'J = 3/2',
                'case': 'a',
                'dimension': 4,
                'index': '3/2',
                'kramers': True,
                'level': 'Dhalf',
                'operators': {
                    'even': [
                        {'corepresentation': 'D', 'index': '0', 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': '2', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'D', 'index': '1', 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': '3', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [2],
                        'electric-toroidal': [2],
                        'magnetic': [1],
                        'magnetic-toroidal': [1]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 0]},
                    'electric-toroidal': {'count': [1, 0, 1, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 1, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1, 0, 1]},
                    'electric-toroidal': {'denominator': [], 'numerator': [1, 0, 1]},
                    'magnetic': {'denominator': [], 'numerator': [0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': [0, 1, 0, 1]}
                }
            },
            {
                'alias': 'J = 5/2',
                'case': 'a',
                'dimension': 6,
                'index': '5/2',
                'kramers': True,
                'level': 'Dhalf',
                'operators': {
                    'even': [
                        {'corepresentation': 'D', 'index': '0', 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': '2', 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': '4', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'D', 'index': '1', 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': '3', 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': '5', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [2],
                        'electric-toroidal': [2],
                        'magnetic': [1],
                        'magnetic-toroidal': [1]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [1, 0, 1, 0, 1]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 1, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [], 'numerator': [1, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [], 'numerator': [0, 1, 0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': [0, 1, 0, 1, 0, 1]}
                }
            },
            {
                'alias': 'J = 7/2',
                'case': 'a',
                'dimension': 8,
                'index': '7/2',
                'kramers': True,
                'level': 'Dhalf',
                'operators': {
                    'even': [
                        {'corepresentation': 'D', 'index': '0', 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': '2', 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': '4', 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': '6', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'D', 'index': '1', 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': '3', 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': '5', 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': '7', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [2],
                        'electric-toroidal': [2],
                        'magnetic': [1],
                        'magnetic-toroidal': [1]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [1, 0, 1, 0, 1]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 1, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1, 0, 1, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [], 'numerator': [1, 0, 1, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [], 'numerator': [0, 1, 0, 1, 0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': [0, 1, 0, 1, 0, 1, 0, 1]}
                }
            }
        ],
        'symbols': {'index': 'j', 'rank': 'K'}
    },
    'schema': 'point-group-atlas/magnetic-double/group-continuous/1',
    'spin_orbitals': 'double/SU2#/spin_orbitals',
    'subduction_corepresentations': {
        'g': [
            [{'corepresentation': 'Dhalf', 'index': Rational(1,2), 'multiplicity': 1}],
            [{'corepresentation': 'Dhalf', 'index': Rational(3,2), 'multiplicity': 1}],
            [{'corepresentation': 'Dhalf', 'index': Rational(5,2), 'multiplicity': 1}],
            [{'corepresentation': 'Dhalf', 'index': Rational(7,2), 'multiplicity': 1}],
            [{'corepresentation': 'Dhalf', 'index': Rational(9,2), 'multiplicity': 1}],
            [{'corepresentation': 'Dhalf', 'index': Rational(11,2), 'multiplicity': 1}],
            [{'corepresentation': 'Dhalf', 'index': Rational(13,2), 'multiplicity': 1}]
        ],
        'rule': "D^(J,p) | SU(2)1' = D^(J)   [independent of p]",
        'twoJ_max': 13,
        'u': [
            [{'corepresentation': 'Dhalf', 'index': Rational(1,2), 'multiplicity': 1}],
            [{'corepresentation': 'Dhalf', 'index': Rational(3,2), 'multiplicity': 1}],
            [{'corepresentation': 'Dhalf', 'index': Rational(5,2), 'multiplicity': 1}],
            [{'corepresentation': 'Dhalf', 'index': Rational(7,2), 'multiplicity': 1}],
            [{'corepresentation': 'Dhalf', 'index': Rational(9,2), 'multiplicity': 1}],
            [{'corepresentation': 'Dhalf', 'index': Rational(11,2), 'multiplicity': 1}],
            [{'corepresentation': 'Dhalf', 'index': Rational(13,2), 'multiplicity': 1}]
        ]
    },
    'subgroup_classes': {
        'classes': 'magnetic/SO3-1p#/subgroup_classes',
        'continuous': [
            {'preimage': 'double/2Cinf#', 'sections': []},
            {'preimage': 'magnetic-double/2Cinf-1p#', 'sections': []},
            {'preimage': 'double/2Dinf#', 'sections': []},
            {'preimage': 'magnetic-double/2Dinf-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2Dinf-Cinf#', 'sections': []},
            {'preimage': 'double/SU2#', 'sections': []}
        ],
        'finite': [
            {'preimage': 'double/2C1#', 'sections': ['double/C1#']},
            {'preimage': 'magnetic-double/2C1-1p#', 'sections': []},
            {'preimage': 'double/2C2#', 'sections': []},
            {'preimage': 'magnetic-double/2C2-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C2-C1#', 'sections': ['magnetic-double/C2-C1#']},
            {'preimage': 'double/2C3#', 'sections': ['double/C3#']},
            {'preimage': 'magnetic-double/2C3-1p#', 'sections': []},
            {'preimage': 'double/2C4#', 'sections': []},
            {'preimage': 'magnetic-double/2C4-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C4-C2#', 'sections': []},
            {'preimage': 'double/2C5#', 'sections': ['double/C5#']},
            {'preimage': 'magnetic-double/2C5-1p#', 'sections': []},
            {'preimage': 'double/2C6#', 'sections': []},
            {'preimage': 'magnetic-double/2C6-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C6-C3#', 'sections': ['magnetic-double/C6-C3#']},
            {'preimage': 'double/2C7#', 'sections': ['double/C7#']},
            {'preimage': 'magnetic-double/2C7-1p#', 'sections': []},
            {'preimage': 'double/2C8#', 'sections': []},
            {'preimage': 'magnetic-double/2C8-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C8-C4#', 'sections': []},
            {'preimage': 'double/2C9#', 'sections': ['double/C9#']},
            {'preimage': 'magnetic-double/2C9-1p#', 'sections': []},
            {'preimage': 'double/2C10#', 'sections': []},
            {'preimage': 'magnetic-double/2C10-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C10-C5#', 'sections': ['magnetic-double/C10-C5#']},
            {'preimage': 'double/2C11#', 'sections': ['double/C11#']},
            {'preimage': 'magnetic-double/2C11-1p#', 'sections': []},
            {'preimage': 'double/2C12#', 'sections': []},
            {'preimage': 'magnetic-double/2C12-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2C12-C6#', 'sections': []},
            {'preimage': 'double/2D2#', 'sections': []},
            {'preimage': 'magnetic-double/2D2-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D2-C2#', 'sections': []},
            {'preimage': 'double/2D3#', 'sections': []},
            {'preimage': 'magnetic-double/2D3-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D3-C3#', 'sections': ['magnetic-double/D3-C3#']},
            {'preimage': 'double/2D4#', 'sections': []},
            {'preimage': 'magnetic-double/2D4-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D4-C4#', 'sections': []},
            {'preimage': 'magnetic-double/2D4-D2#', 'sections': []},
            {'preimage': 'double/2D5#', 'sections': []},
            {'preimage': 'magnetic-double/2D5-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D5-C5#', 'sections': ['magnetic-double/D5-C5#']},
            {'preimage': 'double/2D6#', 'sections': []},
            {'preimage': 'magnetic-double/2D6-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D6-C6#', 'sections': []},
            {'preimage': 'magnetic-double/2D6-D3#', 'sections': []},
            {'preimage': 'double/2D7#', 'sections': []},
            {'preimage': 'magnetic-double/2D7-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D7-C7#', 'sections': ['magnetic-double/D7-C7#']},
            {'preimage': 'double/2D8#', 'sections': []},
            {'preimage': 'magnetic-double/2D8-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D8-C8#', 'sections': []},
            {'preimage': 'magnetic-double/2D8-D4#', 'sections': []},
            {'preimage': 'double/2D9#', 'sections': []},
            {'preimage': 'magnetic-double/2D9-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D9-C9#', 'sections': ['magnetic-double/D9-C9#']},
            {'preimage': 'double/2D10#', 'sections': []},
            {'preimage': 'magnetic-double/2D10-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D10-C10#', 'sections': []},
            {'preimage': 'magnetic-double/2D10-D5#', 'sections': []},
            {'preimage': 'double/2D11#', 'sections': []},
            {'preimage': 'magnetic-double/2D11-1p#', 'sections': []},
            {
                'preimage': 'magnetic-double/2D11-C11#',
                'sections': ['magnetic-double/D11-C11#']
            },
            {'preimage': 'double/2D12#', 'sections': []},
            {'preimage': 'magnetic-double/2D12-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2D12-C12#', 'sections': []},
            {'preimage': 'magnetic-double/2D12-D6#', 'sections': []},
            {'preimage': 'double/2T#', 'sections': []},
            {'preimage': 'magnetic-double/2T-1p#', 'sections': []},
            {'preimage': 'double/2O#', 'sections': []},
            {'preimage': 'magnetic-double/2O-1p#', 'sections': []},
            {'preimage': 'magnetic-double/2O-T#', 'sections': []},
            {'preimage': 'double/2I#', 'sections': []},
            {'preimage': 'magnetic-double/2I-1p#', 'sections': []}
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [
                {
                    'corepresentation': 'D',
                    'index_range': {'from': '0', 'step': 2, 'symbol': 'K', 'to': '2j-1'},
                    'multiplicity': 1
                }
            ],
            'corepresentation': 'Dhalf',
            'cubes': [
                {
                    'j': Rational(1,2),
                    'terms': [{'corepresentation': 'Dhalf', 'index': Rational(3,2), 'multiplicity': 1}]
                },
                {
                    'j': Rational(3,2),
                    'terms': [
                        {'corepresentation': 'Dhalf', 'index': Rational(3,2), 'multiplicity': 1},
                        {'corepresentation': 'Dhalf', 'index': Rational(5,2), 'multiplicity': 1},
                        {'corepresentation': 'Dhalf', 'index': Rational(9,2), 'multiplicity': 1}
                    ]
                },
                {
                    'j': Rational(5,2),
                    'terms': [
                        {'corepresentation': 'Dhalf', 'index': Rational(3,2), 'multiplicity': 1},
                        {'corepresentation': 'Dhalf', 'index': Rational(5,2), 'multiplicity': 1},
                        {'corepresentation': 'Dhalf', 'index': Rational(7,2), 'multiplicity': 1},
                        {'corepresentation': 'Dhalf', 'index': Rational(9,2), 'multiplicity': 1},
                        {'corepresentation': 'Dhalf', 'index': Rational(11,2), 'multiplicity': 1},
                        {'corepresentation': 'Dhalf', 'index': Rational(15,2), 'multiplicity': 1}
                    ]
                },
                {
                    'j': Rational(7,2),
                    'terms': [
                        {'corepresentation': 'Dhalf', 'index': Rational(3,2), 'multiplicity': 1},
                        {'corepresentation': 'Dhalf', 'index': Rational(5,2), 'multiplicity': 1},
                        {'corepresentation': 'Dhalf', 'index': Rational(7,2), 'multiplicity': 1},
                        {'corepresentation': 'Dhalf', 'index': Rational(9,2), 'multiplicity': 2},
                        {'corepresentation': 'Dhalf', 'index': Rational(11,2), 'multiplicity': 1},
                        {'corepresentation': 'Dhalf', 'index': Rational(13,2), 'multiplicity': 1},
                        {'corepresentation': 'Dhalf', 'index': Rational(15,2), 'multiplicity': 1},
                        {'corepresentation': 'Dhalf', 'index': Rational(17,2), 'multiplicity': 1},
                        {'corepresentation': 'Dhalf', 'index': Rational(21,2), 'multiplicity': 1}
                    ]
                }
            ],
            'index': 'j',
            'symmetrized_cube': [
                {
                    'corepresentation': 'Dhalf',
                    'index_range': {'from': '1/2', 'step': 1, 'symbol': 'K', 'to': '3j'},
                    'multiplicity': 'the coefficient of t^(3j-K) in (1-t^(2j+1))(1-t^(2j+2))(1-t^(2j+3))/((1-t^2)(1-t^3))'
                }
            ],
            'symmetrized_square': [
                {
                    'corepresentation': 'D',
                    'index_range': {'from': '1', 'step': 2, 'symbol': 'K', 'to': '2j'},
                    'multiplicity': 1
                }
            ]
        }
    ],
    'unitary_irreps': 'double/SU2#/character_functions/irrep_families',
    'vector_corepresentations': 'magnetic/SO3-1p#/corepresentations',
    'vector_products': 'magnetic/SO3-1p#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 1, '2,1': 0, '2,2': 2, '3,1': 1},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 1, '2,1': 2, '2,2': 2, '3,1': 1},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 1, '2,1': 2, '2,2': 2, '3,1': 1},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 1, '2,1': 2, '2,2': 2, '3,1': 1},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1/2',
            'level': 'Dhalf',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1]},
                'axial_odd': {'denominator': [1], 'numerator': [1]},
                'polar_even': {'denominator': [2], 'numerator': [1]},
                'polar_odd': {'denominator': [1], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 5, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 3, '2,1': 3, '2,2': 5, '3,1': 3},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 3, '2,1': 3, '2,2': 5, '3,1': 3},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 5, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '3/2',
            'level': 'Dhalf',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [1], 'numerator': [1, 0, 1]},
                'polar_even': {'denominator': [2], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [1], 'numerator': [1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '5/2',
            'level': 'Dhalf',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1]},
                'axial_odd': {'denominator': [1], 'numerator': [1, 0, 1, 0, 1]},
                'polar_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [1], 'numerator': [1, 0, 1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '7/2',
            'level': 'Dhalf',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1]},
                'axial_odd': {'denominator': [1], 'numerator': [1, 0, 1, 0, 1, 0, 1]},
                'polar_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [1], 'numerator': [1, 0, 1, 0, 1, 0, 1]}
            }
        }
    ]
}
