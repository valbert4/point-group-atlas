# 2O3-SO3 (Pin^-(3)(SU(2))): data/json/2O3-SO3.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_components': [
        {
            'component': 'iCphi',
            'inverse': {'component': 'iCphi', 't_multiplier': -1, 't_offset': [1, 1]},
            'square': {'component': 'Cphi', 't_multiplier': 2, 't_offset': [1, 1]}
        }
    ],
    'class_space': 'double/SU2#/character_functions/class_space',
    'clebsch_gordan': {
        'corepresentations': ['D', 'Dhalf'],
        'group': 'Pin^-(3)(SU(2))',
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
                    {'c': 'D^(1)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(1)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(3/2)',
                'couplings': [
                    {'c': 'D^(1)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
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
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(3)',
                'couplings': [
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 5,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(7/2)',
                'couplings': [
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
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
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 8,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(5)',
                'couplings': [
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 9,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(11/2)',
                'couplings': [
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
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
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 12,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(7)',
                'couplings': [
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 13,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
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
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 16,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(9)',
                'couplings': [
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 17,
                'table': 'double/SU2#/clebsch_gordan/files/1'
            },
            {
                'a': 'D^(1/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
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
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/2'
            },
            {
                'a': 'D^(1)',
                'b': 'D^(5/2)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/2'
            },
            {
                'a': 'D^(1)',
                'b': 'D^(7/2)',
                'couplings': [
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/2'
            },
            {
                'a': 'D^(1)',
                'b': 'D^(9/2)',
                'couplings': [
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/2'
            },
            {
                'a': 'D^(1)',
                'b': 'D^(11/2)',
                'couplings': [
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/2'
            },
            {
                'a': 'D^(1)',
                'b': 'D^(13/2)',
                'couplings': [
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 5,
                'table': 'double/SU2#/clebsch_gordan/files/2'
            },
            {
                'a': 'D^(1)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 6,
                'table': 'double/SU2#/clebsch_gordan/files/2'
            },
            {
                'a': 'D^(1)',
                'b': 'D^(17/2)',
                'couplings': [
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 7,
                'table': 'double/SU2#/clebsch_gordan/files/2'
            },
            {
                'a': 'D^(1)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 8,
                'table': 'double/SU2#/clebsch_gordan/files/2'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(3/2)',
                'couplings': [
                    {'c': 'D^(0)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(1)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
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
                    {'c': 'D^(1)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(3)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(7/2)',
                'couplings': [
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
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
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 6,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(5)',
                'couplings': [
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 7,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(11/2)',
                'couplings': [
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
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
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 10,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(7)',
                'couplings': [
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 11,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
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
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 14,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(9)',
                'couplings': [
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 15,
                'table': 'double/SU2#/clebsch_gordan/files/3'
            },
            {
                'a': 'D^(3/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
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
                    {'c': 'D^(1)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(3)',
                'couplings': [
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(7/2)',
                'couplings': [
                    {'c': 'D^(1)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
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
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(5)',
                'couplings': [
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 5,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(11/2)',
                'couplings': [
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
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
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 8,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(7)',
                'couplings': [
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 9,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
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
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 12,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(9)',
                'couplings': [
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 13,
                'table': 'double/SU2#/clebsch_gordan/files/5'
            },
            {
                'a': 'D^(5/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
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
                    {'c': 'D^(1/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/6'
            },
            {
                'a': 'D^(3)',
                'b': 'D^(9/2)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/6'
            },
            {
                'a': 'D^(3)',
                'b': 'D^(11/2)',
                'couplings': [
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/6'
            },
            {
                'a': 'D^(3)',
                'b': 'D^(13/2)',
                'couplings': [
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/6'
            },
            {
                'a': 'D^(3)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/6'
            },
            {
                'a': 'D^(3)',
                'b': 'D^(17/2)',
                'couplings': [
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 5,
                'table': 'double/SU2#/clebsch_gordan/files/6'
            },
            {
                'a': 'D^(3)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 6,
                'table': 'double/SU2#/clebsch_gordan/files/6'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(7/2)',
                'couplings': [
                    {'c': 'D^(0)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(1)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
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
                    {'c': 'D^(1)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(5)',
                'couplings': [
                    {'c': 'D^(3/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(11/2)',
                'couplings': [
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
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
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 6,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(7)',
                'couplings': [
                    {'c': 'D^(7/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 7,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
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
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 10,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(9)',
                'couplings': [
                    {'c': 'D^(11/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 11,
                'table': 'double/SU2#/clebsch_gordan/files/7'
            },
            {
                'a': 'D^(7/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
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
                    {'c': 'D^(1)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/9'
            },
            {
                'a': 'D^(9/2)',
                'b': 'D^(5)',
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
                    {'c': 'D^(19/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/9'
            },
            {
                'a': 'D^(9/2)',
                'b': 'D^(11/2)',
                'couplings': [
                    {'c': 'D^(1)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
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
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/9'
            },
            {
                'a': 'D^(9/2)',
                'b': 'D^(7)',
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
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 5,
                'table': 'double/SU2#/clebsch_gordan/files/9'
            },
            {
                'a': 'D^(9/2)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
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
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 8,
                'table': 'double/SU2#/clebsch_gordan/files/9'
            },
            {
                'a': 'D^(9/2)',
                'b': 'D^(9)',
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
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 9,
                'table': 'double/SU2#/clebsch_gordan/files/9'
            },
            {
                'a': 'D^(9/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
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
                    {'c': 'D^(21/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/10'
            },
            {
                'a': 'D^(5)',
                'b': 'D^(13/2)',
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
                    {'c': 'D^(23/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/10'
            },
            {
                'a': 'D^(5)',
                'b': 'D^(15/2)',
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
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/10'
            },
            {
                'a': 'D^(5)',
                'b': 'D^(17/2)',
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
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/10'
            },
            {
                'a': 'D^(5)',
                'b': 'D^(19/2)',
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
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/10'
            },
            {
                'a': 'D^(11/2)',
                'b': 'D^(11/2)',
                'couplings': [
                    {'c': 'D^(0)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(1)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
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
                    {'c': 'D^(1)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/11'
            },
            {
                'a': 'D^(11/2)',
                'b': 'D^(7)',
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
                    {'c': 'D^(25/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/11'
            },
            {
                'a': 'D^(11/2)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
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
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 6,
                'table': 'double/SU2#/clebsch_gordan/files/11'
            },
            {
                'a': 'D^(11/2)',
                'b': 'D^(9)',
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
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 7,
                'table': 'double/SU2#/clebsch_gordan/files/11'
            },
            {
                'a': 'D^(11/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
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
                    {'c': 'D^(1)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/13'
            },
            {
                'a': 'D^(13/2)',
                'b': 'D^(7)',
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
                    {'c': 'D^(27/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/13'
            },
            {
                'a': 'D^(13/2)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(1)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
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
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 4,
                'table': 'double/SU2#/clebsch_gordan/files/13'
            },
            {
                'a': 'D^(13/2)',
                'b': 'D^(9)',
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
                    {'c': 'D^(31/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 5,
                'table': 'double/SU2#/clebsch_gordan/files/13'
            },
            {
                'a': 'D^(13/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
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
                    {'c': 'D^(29/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/14'
            },
            {
                'a': 'D^(7)',
                'b': 'D^(17/2)',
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
                    {'c': 'D^(31/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/14'
            },
            {
                'a': 'D^(7)',
                'b': 'D^(19/2)',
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
                    {'c': 'D^(33/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/14'
            },
            {
                'a': 'D^(15/2)',
                'b': 'D^(15/2)',
                'couplings': [
                    {'c': 'D^(0)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(1)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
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
                    {'c': 'D^(1)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(16)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 2,
                'table': 'double/SU2#/clebsch_gordan/files/15'
            },
            {
                'a': 'D^(15/2)',
                'b': 'D^(9)',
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
                    {'c': 'D^(33/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 3,
                'table': 'double/SU2#/clebsch_gordan/files/15'
            },
            {
                'a': 'D^(15/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(16)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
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
                    {'c': 'D^(1)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(16)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/17'
            },
            {
                'a': 'D^(17/2)',
                'b': 'D^(9)',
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
                    {'c': 'D^(35/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 1,
                'table': 'double/SU2#/clebsch_gordan/files/17'
            },
            {
                'a': 'D^(17/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(1)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(16)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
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
                    {'c': 'D^(37/2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
                ],
                'product': 0,
                'table': 'double/SU2#/clebsch_gordan/files/18'
            },
            {
                'a': 'D^(19/2)',
                'b': 'D^(19/2)',
                'couplings': [
                    {'c': 'D^(0)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(1)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(2)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(3)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(4)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(5)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(6)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(7)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(8)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(9)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(10)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(11)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(12)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(13)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(14)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(15)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(16)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(17)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(18)', 'kappa': 1, 'phase': '1', 'separation': 'unique'},
                    {'c': 'D^(19)', 'kappa': 1, 'phase': '1', 'separation': 'unique'}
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
            "every coupling is volume II's Condon-Shortley block C with the phase 1: <j1 -m1 j2 -m2 | j -M> = (-1)^(j1+j2-j) <j1 m1 j2 m2 | j M> gives (N1 (x) N2) C = C N, N = (-1)^(j+m) on the spinor kets (U_Theta, CONVENTIONS.md 41.1) and (-1)^(J-m) on the vector kets, in the row of m and the column of -m, the representative i~ Theta"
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
            'index': 'j',
            'indicator': {
                'integral': [
                    {
                        'chi': {
                            'f': 'trig',
                            'terms': [
                                {
                                    'cos': Rational(-1,1),
                                    'harmonic': {
                                        'coefficient': 4,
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
                        },
                        'component': 'iCphi',
                        'mass': [1, 1]
                    }
                ],
                'value': 1
            }
        }
    ],
    'domain': 'continuous',
    'frame': 'magnetic/O3-SO3#/frame',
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
        'G': 'double/Pinminus3#',
        'H': 'double/SU2#',
        'abstract_type': 'SU(2) o Z_4',
        'alternative_names': [{'source': None, 'symbol': '2O(3)(SO(3))'}],
        'centralizer': {
            'normalizer_index': {'reason': 'continuous-group', 'value': None},
            'symbol': "2C_i1'"
        },
        'cover_of': 'magnetic/O3-SO3#',
        'gap_smallgroup_id': 'double/Pinminus3#/group/gap_smallgroup_id',
        'hermann_mauguin': "^dinfinfm'",
        'magnetic_type': 'III',
        'normalizer': {'index': 2, 'symbol': "Pin^-(3)1'"},
        'subgroup': 'double/Pinminus3#/subgroup_classes/continuous/5',
        'symbol': 'Pin^-(3)(SU(2))',
        'symmetry_number': 'rotation/O3#/group/symmetry_number'
    },
    'invariants': {
        'binary': {'generators': [], 'ring': 'double/SU2#/invariants/binary'},
        'molien': {'instances': 'double/SU2#/invariants/molien/instances', 'levels': []},
        'two_vectors': 'magnetic/O3-SO3#/invariants/two_vectors',
        'vector_pairs': 'magnetic/O3-SO3#/invariants/vector_pairs'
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
                    'electric': [{'condition': 'K <= 2j', 'count': 1}, {'condition': 'K > 2j', 'count': 0}],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [{'condition': 'K <= 2j', 'count': 1}, {'condition': 'K > 2j', 'count': 0}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            }
        ],
        'file': 'data/level_couplings/2O3-SO3.json.gz',
        'levels': [
            {
                'alias': 'J = 1/2',
                'case': 'a',
                'dimension': 2,
                'index': '1/2',
                'kramers': True,
                'level': 'Dhalf',
                'operators': {
                    'terms': [
                        {'index': '0', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'Du', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [1], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 0, 0, 0]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1, 1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': [1, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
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
                    'terms': [
                        {'index': '0', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'Du', 'multiplicity': 1},
                        {'index': '3', 'irrep': 'Du', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [1, 2], 'magnetic': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 0]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1, 1, 1, 1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': [1, 1, 1, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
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
                    'terms': [
                        {'index': '0', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '4', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'Du', 'multiplicity': 1},
                        {'index': '3', 'irrep': 'Du', 'multiplicity': 1},
                        {'index': '5', 'irrep': 'Du', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [1, 2], 'magnetic': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1, 1, 1, 1, 1, 1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': [1, 1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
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
                    'terms': [
                        {'index': '0', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '4', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '6', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'Du', 'multiplicity': 1},
                        {'index': '3', 'irrep': 'Du', 'multiplicity': 1},
                        {'index': '5', 'irrep': 'Du', 'multiplicity': 1},
                        {'index': '7', 'irrep': 'Du', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [1, 2], 'magnetic': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1, 1, 1, 1, 1, 1, 1, 1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': [1, 1, 1, 1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            }
        ],
        'symbols': {'index': 'j', 'rank': 'K'}
    },
    'level_operators': [
        {
            'corepresentation': 'Dhalf',
            'index': 'j',
            'terms': [
                {
                    'index_range': {'from': '0', 'step': 2, 'symbol': 'K', 'to': '2j-1'},
                    'irrep': 'Dg',
                    'multiplicity': 1
                },
                {
                    'index_range': {'from': '1', 'step': 2, 'symbol': 'K', 'to': '2j'},
                    'irrep': 'Du',
                    'multiplicity': 1
                }
            ]
        }
    ],
    'representative': {'component': 'iCphi', 'turn': [0, 1]},
    'schema': 'point-group-atlas/magnetic-double/group-continuous/1',
    'signs': [{'component': 'Cphi', 'sign': 1}, {'component': 'iCphi', 'sign': -1}],
    'spin_orbitals': 'double/Pinminus3#/spin_orbitals',
    'splitting': [
        {
            'blocks': [
                {
                    'cases': [{'N': Rational(1,1), 'condition': 'always', 'diagonal': Rational(1,1)}],
                    'copy': 1,
                    'corepresentation': 'Dhalf',
                    'index': 'j'
                }
            ],
            'index': 'j',
            'irrep': 'Dhalfg',
            'terms': [{'corepresentation': 'Dhalf', 'index': 'j', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'cases': [
                        {
                            'N': Rational(1,1),
                            'condition': 'always',
                            'diagonal': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                        }
                    ],
                    'copy': 1,
                    'corepresentation': 'Dhalf',
                    'index': 'j'
                }
            ],
            'index': 'j',
            'irrep': 'Dhalfu',
            'terms': [{'corepresentation': 'Dhalf', 'index': 'j', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 4,
            'blocks': [
                {
                    'corepresentation': 'Dhalf',
                    'dim': 2,
                    'from': {'index': '1/2', 'irrep': 'Dhalfg', 'kappa': 1},
                    'index': '1/2',
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'corepresentation': 'Dhalf',
                    'dim': 4,
                    'from': {'index': '3/2', 'irrep': 'Dhalfg', 'kappa': 1},
                    'index': '3/2',
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 2},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 3},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 4}
                    ]
                },
                {
                    'corepresentation': 'Dhalf',
                    'dim': 6,
                    'from': {'index': '5/2', 'irrep': 'Dhalfg', 'kappa': 1},
                    'index': '5/2',
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 2},
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 3},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 4},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 5},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 6}
                    ]
                },
                {
                    'corepresentation': 'Dhalf',
                    'dim': 8,
                    'from': {'index': '7/2', 'irrep': 'Dhalfg', 'kappa': 1},
                    'index': '7/2',
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 2},
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 3},
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 4},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 5},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 6},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 7},
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 8}
                    ]
                }
            ],
            'twoJ_max': 7,
            'twoJ_min': 1,
            'vector_count': 20
        },
        'from': 'double/Pinminus3#/subduction_basis',
        'status': 'split'
    },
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
        'rule': 'D^(J,p) | Pin^-(3)(SU(2)) = D^(J)   [independent of p]',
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
        'classes': 'magnetic/O3-SO3#/subgroup_classes',
        'continuous': [
            {'preimage': 'double/2Cinf#', 'sections': []},
            {'preimage': 'magnetic-double/2Cinfh-Cinf#', 'sections': []},
            {'preimage': 'magnetic-double/2Cinfv-Cinf#', 'sections': []},
            {'preimage': 'double/2Dinf#', 'sections': []},
            {'preimage': 'magnetic-double/2Dinfh-Dinf#', 'sections': []},
            {'preimage': 'double/SU2#', 'sections': []}
        ],
        'finite': [
            {'preimage': 'double/2C1#', 'sections': ['double/C1#']},
            {'preimage': 'double/2C2#', 'sections': []},
            {'preimage': 'double/2C3#', 'sections': ['double/C3#']},
            {'preimage': 'double/2C4#', 'sections': []},
            {'preimage': 'double/2C5#', 'sections': ['double/C5#']},
            {'preimage': 'double/2C6#', 'sections': []},
            {'preimage': 'double/2C7#', 'sections': ['double/C7#']},
            {'preimage': 'double/2C8#', 'sections': []},
            {'preimage': 'double/2C9#', 'sections': ['double/C9#']},
            {'preimage': 'double/2C10#', 'sections': []},
            {'preimage': 'double/2C11#', 'sections': ['double/C11#']},
            {'preimage': 'double/2C12#', 'sections': []},
            {'preimage': 'magnetic-double/2S2-C1#', 'sections': []},
            {'preimage': 'magnetic-double/2S4-C2#', 'sections': []},
            {'preimage': 'magnetic-double/2S6-C3#', 'sections': []},
            {'preimage': 'magnetic-double/2S8-C4#', 'sections': []},
            {'preimage': 'magnetic-double/2S10-C5#', 'sections': []},
            {'preimage': 'magnetic-double/2S12-C6#', 'sections': []},
            {'preimage': 'magnetic-double/2S14-C7#', 'sections': []},
            {'preimage': 'magnetic-double/2S16-C8#', 'sections': []},
            {'preimage': 'magnetic-double/2S18-C9#', 'sections': []},
            {'preimage': 'magnetic-double/2S20-C10#', 'sections': []},
            {'preimage': 'magnetic-double/2S22-C11#', 'sections': []},
            {'preimage': 'magnetic-double/2S24-C12#', 'sections': []},
            {'preimage': 'magnetic-double/2C2h-C2#', 'sections': []},
            {'preimage': 'magnetic-double/2C3h-C3#', 'sections': ['magnetic-double/C3h-C3#']},
            {'preimage': 'magnetic-double/2C4h-C4#', 'sections': []},
            {'preimage': 'magnetic-double/2C5h-C5#', 'sections': ['magnetic-double/C5h-C5#']},
            {'preimage': 'magnetic-double/2C6h-C6#', 'sections': []},
            {'preimage': 'magnetic-double/2C7h-C7#', 'sections': ['magnetic-double/C7h-C7#']},
            {'preimage': 'magnetic-double/2C8h-C8#', 'sections': []},
            {'preimage': 'magnetic-double/2C9h-C9#', 'sections': ['magnetic-double/C9h-C9#']},
            {'preimage': 'magnetic-double/2C10h-C10#', 'sections': []},
            {
                'preimage': 'magnetic-double/2C11h-C11#',
                'sections': ['magnetic-double/C11h-C11#']
            },
            {'preimage': 'magnetic-double/2C12h-C12#', 'sections': []},
            {'preimage': 'magnetic-double/2C1v-C1#', 'sections': ['magnetic-double/C1v-C1#']},
            {'preimage': 'magnetic-double/2C2v-C2#', 'sections': []},
            {'preimage': 'magnetic-double/2C3v-C3#', 'sections': ['magnetic-double/C3v-C3#']},
            {'preimage': 'magnetic-double/2C4v-C4#', 'sections': []},
            {'preimage': 'magnetic-double/2C5v-C5#', 'sections': ['magnetic-double/C5v-C5#']},
            {'preimage': 'magnetic-double/2C6v-C6#', 'sections': []},
            {'preimage': 'magnetic-double/2C7v-C7#', 'sections': ['magnetic-double/C7v-C7#']},
            {'preimage': 'magnetic-double/2C8v-C8#', 'sections': []},
            {'preimage': 'magnetic-double/2C9v-C9#', 'sections': ['magnetic-double/C9v-C9#']},
            {'preimage': 'magnetic-double/2C10v-C10#', 'sections': []},
            {
                'preimage': 'magnetic-double/2C11v-C11#',
                'sections': ['magnetic-double/C11v-C11#']
            },
            {'preimage': 'magnetic-double/2C12v-C12#', 'sections': []},
            {'preimage': 'double/2D2#', 'sections': []},
            {'preimage': 'double/2D3#', 'sections': []},
            {'preimage': 'double/2D4#', 'sections': []},
            {'preimage': 'double/2D5#', 'sections': []},
            {'preimage': 'double/2D6#', 'sections': []},
            {'preimage': 'double/2D7#', 'sections': []},
            {'preimage': 'double/2D8#', 'sections': []},
            {'preimage': 'double/2D9#', 'sections': []},
            {'preimage': 'double/2D10#', 'sections': []},
            {'preimage': 'double/2D11#', 'sections': []},
            {'preimage': 'double/2D12#', 'sections': []},
            {'preimage': 'magnetic-double/2D2h-D2#', 'sections': []},
            {'preimage': 'magnetic-double/2D3h-D3#', 'sections': []},
            {'preimage': 'magnetic-double/2D4h-D4#', 'sections': []},
            {'preimage': 'magnetic-double/2D5h-D5#', 'sections': []},
            {'preimage': 'magnetic-double/2D6h-D6#', 'sections': []},
            {'preimage': 'magnetic-double/2D7h-D7#', 'sections': []},
            {'preimage': 'magnetic-double/2D8h-D8#', 'sections': []},
            {'preimage': 'magnetic-double/2D9h-D9#', 'sections': []},
            {'preimage': 'magnetic-double/2D10h-D10#', 'sections': []},
            {'preimage': 'magnetic-double/2D11h-D11#', 'sections': []},
            {'preimage': 'magnetic-double/2D12h-D12#', 'sections': []},
            {'preimage': 'magnetic-double/2D2d-D2#', 'sections': []},
            {'preimage': 'magnetic-double/2D3d-D3#', 'sections': []},
            {'preimage': 'magnetic-double/2D4d-D4#', 'sections': []},
            {'preimage': 'magnetic-double/2D5d-D5#', 'sections': []},
            {'preimage': 'magnetic-double/2D6d-D6#', 'sections': []},
            {'preimage': 'magnetic-double/2D7d-D7#', 'sections': []},
            {'preimage': 'magnetic-double/2D8d-D8#', 'sections': []},
            {'preimage': 'magnetic-double/2D9d-D9#', 'sections': []},
            {'preimage': 'magnetic-double/2D10d-D10#', 'sections': []},
            {'preimage': 'magnetic-double/2D11d-D11#', 'sections': []},
            {'preimage': 'magnetic-double/2D12d-D12#', 'sections': []},
            {'preimage': 'double/2T#', 'sections': []},
            {'preimage': 'magnetic-double/2Th-T#', 'sections': []},
            {'preimage': 'magnetic-double/2Td-T#', 'sections': []},
            {'preimage': 'double/2O#', 'sections': []},
            {'preimage': 'magnetic-double/2Oh-O#', 'sections': []},
            {'preimage': 'double/2I#', 'sections': []},
            {'preimage': 'magnetic-double/2Ih-I#', 'sections': []}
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
    'vector_corepresentations': 'magnetic/O3-SO3#/corepresentations',
    'vector_products': 'magnetic/O3-SO3#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 1, '2,1': 2, '2,2': 2, '3,1': 1},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 1, '2,1': 2, '2,2': 2, '3,1': 1},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 1, '2,1': 2, '2,2': 2, '3,1': 1},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 1, '2,1': 0, '2,2': 2, '3,1': 1},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1/2',
            'level': 'Dhalf',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1]},
                'axial_odd': {'denominator': [1], 'numerator': [1]},
                'polar_even': {'denominator': [1], 'numerator': [1]},
                'polar_odd': {'denominator': [2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 3, '2,1': 3, '2,2': 5, '3,1': 3},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 3, '2,1': 3, '2,2': 5, '3,1': 3},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 5, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 5, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '3/2',
            'level': 'Dhalf',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [1], 'numerator': [1, 0, 1]},
                'polar_even': {'denominator': [1], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [2], 'numerator': [1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '5/2',
            'level': 'Dhalf',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1]},
                'axial_odd': {'denominator': [1], 'numerator': [1, 0, 1, 0, 1]},
                'polar_even': {'denominator': [1], 'numerator': [1, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '7/2',
            'level': 'Dhalf',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1]},
                'axial_odd': {'denominator': [1], 'numerator': [1, 0, 1, 0, 1, 0, 1]},
                'polar_even': {'denominator': [1], 'numerator': [1, 0, 1, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1]}
            }
        }
    ]
}
