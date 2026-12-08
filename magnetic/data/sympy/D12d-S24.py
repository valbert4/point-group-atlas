# D12d-S24 (D_12d(S_24)): data/json/D12d-S24.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': [
            'A',
            'B',
            '1E1',
            '2E1',
            '1E2',
            '2E2',
            '1E3',
            '2E3',
            '1E4',
            '2E4',
            '1E5',
            '2E5',
            '1E6',
            '2E6',
            '1E7',
            '2E7',
            '1E8',
            '2E8',
            '1E9',
            '2E9',
            '1E10',
            '2E10',
            '1E11',
            '2E11'
        ],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': 'A',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': 'B',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E1',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E1',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E2',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E2',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E3',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E3',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E4',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E4',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E5',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E5',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E6',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E6',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E7',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E7',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E8',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E8',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E9',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E9',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': 'B',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E1',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E1',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E2',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E2',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E3',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E3',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E4',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E4',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E5',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E5',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E6',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E6',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E7',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E7',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E8',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E8',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E9',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E9',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E1',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E1',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E2',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E2',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E3',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E3',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E4',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E4',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E5',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E5',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E6',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/57/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E6',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E7',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E7',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E8',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E8',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/62/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E9',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E9',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/65/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/66/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E11',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E1',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E2',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/70/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E2',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/71/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E3',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/72/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E3',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/73/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E4',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/74/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E4',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/75/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E5',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/76/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E5',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/77/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E6',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/78/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E6',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/79/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E7',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/80/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E7',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/81/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E8',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/82/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E8',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/83/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E9',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/84/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E9',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/85/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/86/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/87/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/88/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E11',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/89/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E2',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/90/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E2',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/91/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E3',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/92/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E3',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/93/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E4',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/94/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E4',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/95/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E5',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/96/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E5',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/97/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E6',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/98/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E6',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/99/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E7',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/100/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E7',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/101/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E8',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/102/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E8',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/103/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E9',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/104/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E9',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/105/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E10',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/106/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/107/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/108/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/109/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E2',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/110/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E3',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/111/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E3',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/112/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E4',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/113/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E4',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/114/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E5',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/115/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E5',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/116/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E6',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/117/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E6',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/118/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E7',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/119/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E7',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/120/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E8',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/121/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E8',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/122/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E9',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/123/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E9',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/124/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/125/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E10',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/126/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/127/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/128/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E3',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/129/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E3',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/130/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E4',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/131/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E4',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/132/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E5',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/133/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E5',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/134/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E6',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/135/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E6',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/136/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E7',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/137/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E7',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/138/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E8',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/139/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E8',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/140/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E9',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/141/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E9',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/142/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/143/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/144/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/145/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/146/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E3',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/147/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E4',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/148/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E4',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/149/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E5',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/150/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E5',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/151/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E6',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/152/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E6',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/153/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E7',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/154/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E7',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/155/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E8',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/156/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E8',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/157/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E9',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/158/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E9',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/159/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/160/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/161/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/162/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/163/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E4',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/164/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E4',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/165/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E5',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/166/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E5',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/167/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E6',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/168/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E6',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/169/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E7',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/170/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E7',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/171/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E8',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/172/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E8',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/173/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E9',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/174/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E9',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/175/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/176/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/177/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/178/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/179/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E4',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/180/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E5',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/181/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E5',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/182/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E6',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/183/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E6',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/184/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E7',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/185/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E7',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/186/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E8',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/187/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E8',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/188/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E9',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/189/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E9',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/190/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/191/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/192/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/193/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/194/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E5',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/195/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E5',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/196/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E6',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/197/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E6',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/198/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E7',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/199/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E7',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/200/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E8',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/201/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E8',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/202/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E9',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/203/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E9',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/204/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/205/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/206/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/207/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/208/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E5',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/209/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E6',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/210/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E6',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/211/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E7',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/212/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E7',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/213/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E8',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/214/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E8',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/215/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E9',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/216/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E9',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/217/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/218/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/219/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/220/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/221/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E6',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/222/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E6',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/223/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E7',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/224/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E7',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/225/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E8',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/226/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E8',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/227/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E9',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/228/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E9',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/229/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/230/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/231/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/232/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/233/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E6',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/234/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E7',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/235/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E7',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/236/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E8',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/237/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E8',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/238/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E9',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/239/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E9',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/240/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/241/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/242/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/243/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/244/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E7',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/245/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E7',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/246/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E8',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/247/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E8',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/248/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E9',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/249/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E9',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/250/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/251/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/252/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/253/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/254/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E7',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/255/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E8',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/256/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E8',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/257/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E9',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/258/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E9',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/259/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/260/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/261/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/262/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/263/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E8',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/264/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E8',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/265/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E9',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/266/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E9',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/267/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/268/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/269/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/270/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/271/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E8',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/272/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E9',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/273/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E9',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/274/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/275/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/276/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/277/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/278/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E9',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/279/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E9',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/280/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/281/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/282/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/283/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/284/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E9',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/285/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/286/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/287/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/288/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/289/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '1E10',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/290/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '2E10',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/291/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/292/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/293/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '2E10',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/294/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/295/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/296/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '1E11',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/297/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '2E11',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/298/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '2E11',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S24#/clebsch_gordan/products/299/couplings/0',
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [
            [
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1)
            ],
            [
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1)
            ],
            [
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24)))
            ],
            [
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24)))
            ],
            [
                Rational(1,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
            ],
            [
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)))
            ],
            [
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8)))
            ],
            [
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)))
            ],
            [
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3)))
            ],
            [
                Rational(1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))
            ],
            [
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24)))
            ],
            [
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
            ],
            [
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24)))
            ],
            [
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24)))
            ],
            [
                Rational(1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))
            ],
            [
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3)))
            ],
            [
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)))
            ],
            [
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8)))
            ],
            [
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)))
            ],
            [
                Rational(1,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
            ],
            [
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24)))
            ],
            [
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24)))
            ]
        ],
        'classes': [
            ['E'],
            ['C12'],
            ['C6'],
            ['C4'],
            ['C3'],
            ['C125'],
            ['C2'],
            ['C127'],
            ['C32'],
            ['C43'],
            ['C65'],
            ['C1211'],
            ['S24'],
            ['S8'],
            ['S245'],
            ['S247'],
            ['S83'],
            ['S2411'],
            ['S2413'],
            ['S85'],
            ['S2417'],
            ['S2419'],
            ['S87'],
            ['S2423']
        ],
        'rows': [
            ['A'],
            ['B'],
            ['1E1'],
            ['2E1'],
            ['1E2'],
            ['2E2'],
            ['1E3'],
            ['2E3'],
            ['1E4'],
            ['2E4'],
            ['1E5'],
            ['2E5'],
            ['1E6'],
            ['2E6'],
            ['1E7'],
            ['2E7'],
            ['1E8'],
            ['2E8'],
            ['1E9'],
            ['2E9'],
            ['1E10'],
            ['2E10'],
            ['1E11'],
            ['2E11']
        ]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'B'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E1'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E1'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E2'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E2'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E3'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E3'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E4'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E4'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E5'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E5'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E6'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E6'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E7'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E7'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E8'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E8'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E9'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E9'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E10'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E10'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E11'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E11'
        }
    ],
    'frame': {
        'matrix': [
            [Rational(1,1), Rational(0,1), Rational(0,1)],
            [Rational(0,1), Rational(1,1), Rational(0,1)],
            [Rational(0,1), Rational(0,1), Rational(1,1)]
        ],
        'node': 'n19'
    },
    'fusion': {
        'corepresentations': [
            'A',
            'B',
            '1E1',
            '2E1',
            '1E2',
            '2E2',
            '1E3',
            '2E3',
            '1E4',
            '2E4',
            '1E5',
            '2E5',
            '1E6',
            '2E6',
            '1E7',
            '2E7',
            '1E8',
            '2E8',
            '1E9',
            '2E9',
            '1E10',
            '2E10',
            '1E11',
            '2E11'
        ],
        'products': [
            {'a': 'A', 'b': 'A', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {'a': 'A', 'b': 'B', 'terms': [{'corepresentation': 'B', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E1', 'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E1', 'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E2', 'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E2', 'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E3', 'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E3', 'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E4', 'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E4', 'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E5', 'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E5', 'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E6', 'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E6', 'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E7', 'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E7', 'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E8', 'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E8', 'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E9', 'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E9', 'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E10', 'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E10', 'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E11', 'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E11', 'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]},
            {'a': 'B', 'b': 'B', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E1', 'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]},
            {'a': 'B', 'b': '2E1', 'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E2', 'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]},
            {'a': 'B', 'b': '2E2', 'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E3', 'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]},
            {'a': 'B', 'b': '2E3', 'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E4', 'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]},
            {'a': 'B', 'b': '2E4', 'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E5', 'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]},
            {'a': 'B', 'b': '2E5', 'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E6', 'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]},
            {'a': 'B', 'b': '2E6', 'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E7', 'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]},
            {'a': 'B', 'b': '2E7', 'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E8', 'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]},
            {'a': 'B', 'b': '2E8', 'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E9', 'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]},
            {'a': 'B', 'b': '2E9', 'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E10', 'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]},
            {'a': 'B', 'b': '2E10', 'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]},
            {'a': 'B', 'b': '1E11', 'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]},
            {'a': 'B', 'b': '2E11', 'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]},
            {'a': '1E1', 'b': '1E1', 'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]},
            {'a': '1E1', 'b': '2E1', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {'a': '1E1', 'b': '1E2', 'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]},
            {'a': '1E1', 'b': '2E2', 'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]},
            {'a': '1E1', 'b': '1E3', 'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]},
            {'a': '1E1', 'b': '2E3', 'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]},
            {'a': '1E1', 'b': '1E4', 'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]},
            {'a': '1E1', 'b': '2E4', 'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]},
            {'a': '1E1', 'b': '1E5', 'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]},
            {'a': '1E1', 'b': '2E5', 'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]},
            {'a': '1E1', 'b': '1E6', 'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]},
            {'a': '1E1', 'b': '2E6', 'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]},
            {'a': '1E1', 'b': '1E7', 'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]},
            {'a': '1E1', 'b': '2E7', 'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]},
            {'a': '1E1', 'b': '1E8', 'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]},
            {'a': '1E1', 'b': '2E8', 'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]},
            {
                'a': '1E1',
                'b': '1E9',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {'a': '1E1', 'b': '2E9', 'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]},
            {
                'a': '1E1',
                'b': '1E10',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E10',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {'a': '1E1', 'b': '1E11', 'terms': [{'corepresentation': 'B', 'multiplicity': 1}]},
            {
                'a': '1E1',
                'b': '2E11',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {'a': '2E1', 'b': '2E1', 'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]},
            {'a': '2E1', 'b': '1E2', 'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]},
            {'a': '2E1', 'b': '2E2', 'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]},
            {'a': '2E1', 'b': '1E3', 'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]},
            {'a': '2E1', 'b': '2E3', 'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]},
            {'a': '2E1', 'b': '1E4', 'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]},
            {'a': '2E1', 'b': '2E4', 'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]},
            {'a': '2E1', 'b': '1E5', 'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]},
            {'a': '2E1', 'b': '2E5', 'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]},
            {'a': '2E1', 'b': '1E6', 'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]},
            {'a': '2E1', 'b': '2E6', 'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]},
            {'a': '2E1', 'b': '1E7', 'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]},
            {'a': '2E1', 'b': '2E7', 'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]},
            {'a': '2E1', 'b': '1E8', 'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]},
            {'a': '2E1', 'b': '2E8', 'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]},
            {'a': '2E1', 'b': '1E9', 'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]},
            {
                'a': '2E1',
                'b': '2E9',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E10',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E10',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E11',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {'a': '2E1', 'b': '2E11', 'terms': [{'corepresentation': 'B', 'multiplicity': 1}]},
            {'a': '1E2', 'b': '1E2', 'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]},
            {'a': '1E2', 'b': '2E2', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {'a': '1E2', 'b': '1E3', 'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]},
            {'a': '1E2', 'b': '2E3', 'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]},
            {'a': '1E2', 'b': '1E4', 'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]},
            {'a': '1E2', 'b': '2E4', 'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]},
            {'a': '1E2', 'b': '1E5', 'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]},
            {'a': '1E2', 'b': '2E5', 'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]},
            {'a': '1E2', 'b': '1E6', 'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]},
            {'a': '1E2', 'b': '2E6', 'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]},
            {'a': '1E2', 'b': '1E7', 'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]},
            {'a': '1E2', 'b': '2E7', 'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]},
            {
                'a': '1E2',
                'b': '1E8',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {'a': '1E2', 'b': '2E8', 'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]},
            {
                'a': '1E2',
                'b': '1E9',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {'a': '1E2', 'b': '2E9', 'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]},
            {'a': '1E2', 'b': '1E10', 'terms': [{'corepresentation': 'B', 'multiplicity': 1}]},
            {
                'a': '1E2',
                'b': '2E10',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '1E11',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '2E11',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {'a': '2E2', 'b': '2E2', 'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]},
            {'a': '2E2', 'b': '1E3', 'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]},
            {'a': '2E2', 'b': '2E3', 'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]},
            {'a': '2E2', 'b': '1E4', 'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]},
            {'a': '2E2', 'b': '2E4', 'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]},
            {'a': '2E2', 'b': '1E5', 'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]},
            {'a': '2E2', 'b': '2E5', 'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]},
            {'a': '2E2', 'b': '1E6', 'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]},
            {'a': '2E2', 'b': '2E6', 'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]},
            {'a': '2E2', 'b': '1E7', 'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]},
            {'a': '2E2', 'b': '2E7', 'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]},
            {'a': '2E2', 'b': '1E8', 'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]},
            {
                'a': '2E2',
                'b': '2E8',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {'a': '2E2', 'b': '1E9', 'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]},
            {
                'a': '2E2',
                'b': '2E9',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '1E10',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {'a': '2E2', 'b': '2E10', 'terms': [{'corepresentation': 'B', 'multiplicity': 1}]},
            {
                'a': '2E2',
                'b': '1E11',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '2E11',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {'a': '1E3', 'b': '1E3', 'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]},
            {'a': '1E3', 'b': '2E3', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {'a': '1E3', 'b': '1E4', 'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]},
            {'a': '1E3', 'b': '2E4', 'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]},
            {'a': '1E3', 'b': '1E5', 'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]},
            {'a': '1E3', 'b': '2E5', 'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]},
            {'a': '1E3', 'b': '1E6', 'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]},
            {'a': '1E3', 'b': '2E6', 'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]},
            {
                'a': '1E3',
                'b': '1E7',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {'a': '1E3', 'b': '2E7', 'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]},
            {
                'a': '1E3',
                'b': '1E8',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {'a': '1E3', 'b': '2E8', 'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]},
            {'a': '1E3', 'b': '1E9', 'terms': [{'corepresentation': 'B', 'multiplicity': 1}]},
            {'a': '1E3', 'b': '2E9', 'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]},
            {
                'a': '1E3',
                'b': '1E10',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E10',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E11',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E11',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {'a': '2E3', 'b': '2E3', 'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]},
            {'a': '2E3', 'b': '1E4', 'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]},
            {'a': '2E3', 'b': '2E4', 'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]},
            {'a': '2E3', 'b': '1E5', 'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]},
            {'a': '2E3', 'b': '2E5', 'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]},
            {'a': '2E3', 'b': '1E6', 'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]},
            {'a': '2E3', 'b': '2E6', 'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]},
            {'a': '2E3', 'b': '1E7', 'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]},
            {
                'a': '2E3',
                'b': '2E7',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {'a': '2E3', 'b': '1E8', 'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]},
            {
                'a': '2E3',
                'b': '2E8',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {'a': '2E3', 'b': '1E9', 'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]},
            {'a': '2E3', 'b': '2E9', 'terms': [{'corepresentation': 'B', 'multiplicity': 1}]},
            {
                'a': '2E3',
                'b': '1E10',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E10',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E11',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E11',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {'a': '1E4', 'b': '1E4', 'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]},
            {'a': '1E4', 'b': '2E4', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {'a': '1E4', 'b': '1E5', 'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]},
            {'a': '1E4', 'b': '2E5', 'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]},
            {
                'a': '1E4',
                'b': '1E6',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {'a': '1E4', 'b': '2E6', 'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]},
            {
                'a': '1E4',
                'b': '1E7',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {'a': '1E4', 'b': '2E7', 'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]},
            {'a': '1E4', 'b': '1E8', 'terms': [{'corepresentation': 'B', 'multiplicity': 1}]},
            {'a': '1E4', 'b': '2E8', 'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]},
            {
                'a': '1E4',
                'b': '1E9',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {'a': '1E4', 'b': '2E9', 'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]},
            {
                'a': '1E4',
                'b': '1E10',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E10',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E11',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E11',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {'a': '2E4', 'b': '2E4', 'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]},
            {'a': '2E4', 'b': '1E5', 'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]},
            {'a': '2E4', 'b': '2E5', 'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]},
            {'a': '2E4', 'b': '1E6', 'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]},
            {
                'a': '2E4',
                'b': '2E6',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {'a': '2E4', 'b': '1E7', 'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]},
            {
                'a': '2E4',
                'b': '2E7',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {'a': '2E4', 'b': '1E8', 'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]},
            {'a': '2E4', 'b': '2E8', 'terms': [{'corepresentation': 'B', 'multiplicity': 1}]},
            {'a': '2E4', 'b': '1E9', 'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]},
            {
                'a': '2E4',
                'b': '2E9',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E10',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E10',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E11',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E11',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E5',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {'a': '1E5', 'b': '2E5', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': '1E5',
                'b': '1E6',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {'a': '1E5', 'b': '2E6', 'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]},
            {'a': '1E5', 'b': '1E7', 'terms': [{'corepresentation': 'B', 'multiplicity': 1}]},
            {'a': '1E5', 'b': '2E7', 'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]},
            {
                'a': '1E5',
                'b': '1E8',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {'a': '1E5', 'b': '2E8', 'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]},
            {
                'a': '1E5',
                'b': '1E9',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {'a': '1E5', 'b': '2E9', 'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]},
            {
                'a': '1E5',
                'b': '1E10',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E10',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E11',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E11',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E5',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {'a': '2E5', 'b': '1E6', 'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]},
            {
                'a': '2E5',
                'b': '2E6',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {'a': '2E5', 'b': '1E7', 'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]},
            {'a': '2E5', 'b': '2E7', 'terms': [{'corepresentation': 'B', 'multiplicity': 1}]},
            {'a': '2E5', 'b': '1E8', 'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]},
            {
                'a': '2E5',
                'b': '2E8',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {'a': '2E5', 'b': '1E9', 'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]},
            {
                'a': '2E5',
                'b': '2E9',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E10',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E10',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E11',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E11',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {'a': '1E6', 'b': '1E6', 'terms': [{'corepresentation': 'B', 'multiplicity': 1}]},
            {'a': '1E6', 'b': '2E6', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': '1E6',
                'b': '1E7',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {'a': '1E6', 'b': '2E7', 'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]},
            {
                'a': '1E6',
                'b': '1E8',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {'a': '1E6', 'b': '2E8', 'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]},
            {'a': '1E6', 'b': '1E9', 'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]},
            {'a': '1E6', 'b': '2E9', 'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]},
            {
                'a': '1E6',
                'b': '1E10',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E10',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '1E11',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E11',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {'a': '2E6', 'b': '2E6', 'terms': [{'corepresentation': 'B', 'multiplicity': 1}]},
            {'a': '2E6', 'b': '1E7', 'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]},
            {
                'a': '2E6',
                'b': '2E7',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {'a': '2E6', 'b': '1E8', 'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]},
            {
                'a': '2E6',
                'b': '2E8',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {'a': '2E6', 'b': '1E9', 'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]},
            {'a': '2E6', 'b': '2E9', 'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]},
            {
                'a': '2E6',
                'b': '1E10',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '2E10',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '1E11',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '2E11',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E7',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {'a': '1E7', 'b': '2E7', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {'a': '1E7', 'b': '1E8', 'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]},
            {'a': '1E7', 'b': '2E8', 'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]},
            {'a': '1E7', 'b': '1E9', 'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]},
            {'a': '1E7', 'b': '2E9', 'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]},
            {
                'a': '1E7',
                'b': '1E10',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E10',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E11',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E11',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E7',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {'a': '2E7', 'b': '1E8', 'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]},
            {'a': '2E7', 'b': '2E8', 'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]},
            {'a': '2E7', 'b': '1E9', 'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]},
            {'a': '2E7', 'b': '2E9', 'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]},
            {
                'a': '2E7',
                'b': '1E10',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E10',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E11',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E11',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {'a': '1E8', 'b': '1E8', 'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]},
            {'a': '1E8', 'b': '2E8', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {'a': '1E8', 'b': '1E9', 'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]},
            {'a': '1E8', 'b': '2E9', 'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]},
            {
                'a': '1E8',
                'b': '1E10',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E10',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E11',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E11',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {'a': '2E8', 'b': '2E8', 'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]},
            {'a': '2E8', 'b': '1E9', 'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]},
            {'a': '2E8', 'b': '2E9', 'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]},
            {
                'a': '2E8',
                'b': '1E10',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E10',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E11',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E11',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {'a': '1E9', 'b': '1E9', 'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]},
            {'a': '1E9', 'b': '2E9', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': '1E9',
                'b': '1E10',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E10',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E11',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E11',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {'a': '2E9', 'b': '2E9', 'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]},
            {
                'a': '2E9',
                'b': '1E10',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E10',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E11',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E11',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '1E10',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {'a': '1E10', 'b': '2E10', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': '1E10',
                'b': '1E11',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '2E11',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '2E10',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '1E11',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '2E11',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '1E11',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {'a': '1E11', 'b': '2E11', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': '2E11',
                'b': '2E11',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'rotation/D12d#',
        'H': 'rotation/S24#',
        'abstract_type': 'rotation/D12d#/group/abstract_type',
        'allowed_properties': [
            {
                'irrep': 'A2',
                'jahn': 'aeV',
                'properties': ['the magnetization'],
                'spaces': ['axial-1']
            },
            {
                'irrep': 'A2',
                'jahn': 'a{V2}',
                'properties': [
                    'the spontaneous Hall effect',
                    'the spontaneous Righi\u2013Leduc effect',
                    'the spontaneous Faraday effect'
                ],
                'spaces': ['axial-1']
            },
            {
                'irrep': 'A2',
                'jahn': 'aV2',
                'properties': [
                    'the electrotoroidic effect',
                    'the spontaneous Nernst effect',
                    'the spontaneous Ettingshausen effect'
                ],
                'spaces': ['polar-2', 'axial-1']
            },
            {
                'irrep': 'B2',
                'jahn': 'aeV[V2]',
                'properties': [
                    'piezomagnetism',
                    'the real part of second-harmonic generation by a magnetic dipole',
                    'the magnetoelectric effect quadratic in the electric field'
                ],
                'spaces': ['piezoelectric']
            },
            {
                'irrep': 'A2',
                'jahn': 'ae[V2]V',
                'properties': ['linear magnetoresistance', 'the magneto-optic Kerr effect'],
                'spaces': ['electrogyration']
            },
            {
                'irrep': 'B2',
                'jahn': 'aeV3',
                'properties': [
                    'the linear magneto-Seebeck effect',
                    'the linear magneto-Peltier effect',
                    'the real part of the second-order susceptibility of a magnetic dipole'
                ],
                'spaces': ['polar-1', 'axial-2', 'piezoelectric']
            },
            {
                'irrep': 'A2',
                'jahn': 'a{V2}[V2]',
                'properties': [
                    'the quadratic anomalous Hall effect',
                    'the quadratic magneto-optic Kerr effect',
                    'nonmutual optical activity'
                ],
                'spaces': ['electrogyration']
            },
            {
                'irrep': 'A2',
                'jahn': 'aV4',
                'properties': ['the imaginary part of the third-order susceptibility'],
                'spaces': ['polar-2', 'axial-1', 'electrogyration', 'electrogyration', 'photoelastic']
            },
            {
                'irrep': 'A2',
                'jahn': 'aV2[V2]',
                'properties': [
                    'the imaginary part of second-harmonic generation induced by an electric field'
                ],
                'spaces': ['electrogyration', 'photoelastic']
            },
            {
                'irrep': 'A2',
                'jahn': 'aV[V3]',
                'properties': ['the imaginary part of third-harmonic generation'],
                'spaces': ['third-harmonic']
            }
        ],
        'antiunitary_character': 'A2',
        'centralizer': {'normalizer_index': 24, 'symbol': "C_2h1'"},
        'gap_smallgroup_id': 'rotation/D12d#/group/gap_smallgroup_id',
        'hermann_mauguin': "-242'm'",
        'images': {
            'axial_even': {'record': {'reason': 'outside-the-catalogue', 'value': None}, 'symbol': 'D_24'},
            'axial_odd': {'record': {'reason': 'outside-the-catalogue', 'value': None}, 'symbol': 'C_24v'},
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D12d#'
            },
            'polar_odd': {
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(1,48)) + Rational(1,2)*exp(2*pi*I*Rational(7,48)) + Rational(-1,2)*exp(2*pi*I*Rational(15,48))),
                        (Rational(1,2)*exp(2*pi*I*Rational(11,48)) + Rational(-1,2)*exp(2*pi*I*Rational(13,48))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,2)*exp(2*pi*I*Rational(11,48)) + Rational(1,2)*exp(2*pi*I*Rational(13,48))),
                        (Rational(1,2)*exp(2*pi*I*Rational(1,48)) + Rational(1,2)*exp(2*pi*I*Rational(7,48)) + Rational(-1,2)*exp(2*pi*I*Rational(15,48))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D12d#'
            }
        },
        'magnetic_type': 'III',
        'node': 'n19',
        'normalizer': {'index': 4, 'symbol': "D_24h1'"},
        'preimage': 'magnetic-double/2D12d-S24#',
        'symbol': 'D_12d(S_24)',
        'symmetry_number': 'rotation/D12d#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/D12d#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '1'}], 'degree': 1}],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'B',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '1E1',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '24'}], 'degree': 24}],
                'hilbert_series': {'denominator': [24], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '2E1',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '24'}], 'degree': 24}],
                'hilbert_series': {'denominator': [24], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '1E2',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '12'}], 'degree': 12}],
                'hilbert_series': {'denominator': [12], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '2E2',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '12'}], 'degree': 12}],
                'hilbert_series': {'denominator': [12], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '1E3',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '8'}], 'degree': 8}],
                'hilbert_series': {'denominator': [8], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '2E3',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '8'}], 'degree': 8}],
                'hilbert_series': {'denominator': [8], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '1E4',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '6'}], 'degree': 6}],
                'hilbert_series': {'denominator': [6], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '2E4',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '6'}], 'degree': 6}],
                'hilbert_series': {'denominator': [6], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '1E5',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '24'}], 'degree': 24}],
                'hilbert_series': {'denominator': [24], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '2E5',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '24'}], 'degree': 24}],
                'hilbert_series': {'denominator': [24], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '1E6',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '4'}], 'degree': 4}],
                'hilbert_series': {'denominator': [4], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '2E6',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '4'}], 'degree': 4}],
                'hilbert_series': {'denominator': [4], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '1E7',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '24'}], 'degree': 24}],
                'hilbert_series': {'denominator': [24], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '2E7',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '24'}], 'degree': 24}],
                'hilbert_series': {'denominator': [24], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '1E8',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '3'}], 'degree': 3}],
                'hilbert_series': {'denominator': [3], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '2E8',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '3'}], 'degree': 3}],
                'hilbert_series': {'denominator': [3], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '1E9',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '8'}], 'degree': 8}],
                'hilbert_series': {'denominator': [8], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '2E9',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '8'}], 'degree': 8}],
                'hilbert_series': {'denominator': [8], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '1E10',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '12'}], 'degree': 12}],
                'hilbert_series': {'denominator': [12], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '2E10',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '12'}], 'degree': 12}],
                'hilbert_series': {'denominator': [12], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '1E11',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '24'}], 'degree': 24}],
                'hilbert_series': {'denominator': [24], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '2E11',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '24'}], 'degree': 24}],
                'hilbert_series': {'denominator': [24], 'numerator': [1]}
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/g/table/0/A1'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/u/table/1/A1'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/g/table/2/A1'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/u/table/3/A1'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/g/table/4/A1'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/u/table/0/A1'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/g/table/1/A1'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/u/table/2/A1'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/g/table/3/A1'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/u/table/4/A1'
            },
            {
                'J': 0,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/g/table/0/A2'
            },
            {
                'J': 1,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/u/table/1/A2'
            },
            {
                'J': 2,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/g/table/2/A2'
            },
            {
                'J': 3,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/u/table/3/A2'
            },
            {
                'J': 4,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/g/table/4/A2'
            },
            {
                'J': 0,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/u/table/0/A2'
            },
            {
                'J': 1,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/g/table/1/A2'
            },
            {
                'J': 2,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/u/table/2/A2'
            },
            {
                'J': 3,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/g/table/3/A2'
            },
            {
                'J': 4,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D12d#/subduction_o3/parities/u/table/4/A2'
            }
        ],
        'rings': {
            'axial_even': {'reason': 'outside-the-catalogue', 'value': None},
            'axial_odd': {'reason': 'outside-the-catalogue', 'value': None},
            'polar_even': 'rotation/D12d#/invariants',
            'polar_odd': 'rotation/D12d#/invariants'
        },
        'two_vectors': {
            'counts': [
                {'a': 1, 'b': 1, 'count': 0},
                {'a': 1, 'b': 2, 'count': 0},
                {'a': 1, 'b': 3, 'count': 0},
                {'a': 1, 'b': 4, 'count': 0},
                {'a': 1, 'b': 5, 'count': 0},
                {'a': 2, 'b': 1, 'count': 3},
                {'a': 2, 'b': 2, 'count': 6},
                {'a': 2, 'b': 3, 'count': 7},
                {'a': 2, 'b': 4, 'count': 10},
                {'a': 3, 'b': 1, 'count': 0},
                {'a': 3, 'b': 2, 'count': 0},
                {'a': 3, 'b': 3, 'count': 0},
                {'a': 4, 'b': 1, 'count': 5},
                {'a': 4, 'b': 2, 'count': 10},
                {'a': 5, 'b': 1, 'count': 0}
            ],
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': [
                {'a': 1, 'b': 1, 'basis': []},
                {'a': 1, 'b': 2, 'basis': []},
                {'a': 1, 'b': 3, 'basis': []},
                {
                    'a': 2,
                    'b': 1,
                    'basis': [
                        {'0,2,0;0,0,1': Rational(1,1), '2,0,0;0,0,1': Rational(1,1)},
                        {'0,1,1;0,1,0': Rational(1,1), '1,0,1;1,0,0': Rational(1,1)},
                        {'0,0,2;0,0,1': Rational(1,1)}
                    ]
                },
                'rotation/D12d#/invariants/vector_pairs/1/polynomials/4',
                {'a': 3, 'b': 1, 'basis': []}
            ]
        },
        'vector_pairs': [
            {
                'counts': 'rotation/D12d#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/D12d#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 1},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 2},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 3},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 2},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 6},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 3}
                ],
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [{'0,1,0;1,0,0': Rational(-1,1), '1,0,0;0,1,0': Rational(1,1)}]
                    },
                    {'a': 1, 'b': 2, 'basis': []},
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {
                                '0,1,0;1,2,0': Rational(-1,1),
                                '0,1,0;3,0,0': Rational(-1,1),
                                '1,0,0;0,3,0': Rational(1,1),
                                '1,0,0;2,1,0': Rational(1,1)
                            },
                            {'0,1,0;1,0,2': Rational(-1,1), '1,0,0;0,1,2': Rational(1,1)}
                        ]
                    },
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/D12d#/invariants/vector_pairs/0/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {
                                '0,3,0;1,0,0': Rational(-1,1),
                                '1,2,0;0,1,0': Rational(1,1),
                                '2,1,0;1,0,0': Rational(-1,1),
                                '3,0,0;0,1,0': Rational(1,1)
                            },
                            {'0,1,2;1,0,0': Rational(-1,1), '1,0,2;0,1,0': Rational(1,1)}
                        ]
                    }
                ]
            },
            {
                'counts': 'rotation/D12d#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/D12d#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/D12d#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/D12d#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/D12d#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/D12d#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 3},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 7},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 5},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {'a': 1, 'b': 2, 'basis': []},
                    {'a': 1, 'b': 3, 'basis': []},
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {'0,2,0;0,0,1': Rational(1,1), '2,0,0;0,0,1': Rational(1,1)},
                            {'0,1,1;0,1,0': Rational(1,1), '1,0,1;1,0,0': Rational(1,1)},
                            {'0,0,2;0,0,1': Rational(1,1)}
                        ]
                    },
                    'rotation/D12d#/invariants/vector_pairs/1/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D12d#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/D12d#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 1},
                    {'a': 1, 'b': 2, 'count': 1},
                    {'a': 1, 'b': 3, 'count': 2},
                    {'a': 1, 'b': 4, 'count': 2},
                    {'a': 1, 'b': 5, 'count': 3},
                    {'a': 2, 'b': 1, 'count': 3},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 7},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 2},
                    {'a': 3, 'b': 2, 'count': 3},
                    {'a': 3, 'b': 3, 'count': 6},
                    {'a': 4, 'b': 1, 'count': 5},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 3}
                ],
                'kinds': ['axial_even', 'axial_odd'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [{'0,1,0;1,0,0': Rational(-1,1), '1,0,0;0,1,0': Rational(1,1)}]
                    },
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [{'0,1,0;1,0,1': Rational(-1,1), '1,0,0;0,1,1': Rational(1,1)}]
                    },
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {
                                '0,1,0;1,2,0': Rational(-1,1),
                                '0,1,0;3,0,0': Rational(-1,1),
                                '1,0,0;0,3,0': Rational(1,1),
                                '1,0,0;2,1,0': Rational(1,1)
                            },
                            {'0,1,0;1,0,2': Rational(-1,1), '1,0,0;0,1,2': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {'0,2,0;0,0,1': Rational(1,1), '2,0,0;0,0,1': Rational(1,1)},
                            {'0,1,1;0,1,0': Rational(1,1), '1,0,1;1,0,0': Rational(1,1)},
                            {'0,0,2;0,0,1': Rational(1,1)}
                        ]
                    },
                    'rotation/D12d#/invariants/vector_pairs/2/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {
                                '0,3,0;1,0,0': Rational(-1,1),
                                '1,2,0;0,1,0': Rational(1,1),
                                '2,1,0;1,0,0': Rational(-1,1),
                                '3,0,0;0,1,0': Rational(1,1)
                            },
                            {'0,1,2;1,0,0': Rational(-1,1), '1,0,2;0,1,0': Rational(1,1)}
                        ]
                    }
                ]
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 2},
                    {'a': 1, 'b': 2, 'count': 3},
                    {'a': 1, 'b': 3, 'count': 4},
                    {'a': 1, 'b': 4, 'count': 5},
                    {'a': 1, 'b': 5, 'count': 6},
                    {'a': 2, 'b': 1, 'count': 3},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 7},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 4},
                    {'a': 3, 'b': 2, 'count': 7},
                    {'a': 3, 'b': 3, 'count': 10},
                    {'a': 4, 'b': 1, 'count': 5},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 6}
                ],
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [
                            {'0,1,0;0,1,0': Rational(1,1), '1,0,0;1,0,0': Rational(1,1)},
                            {'0,0,1;0,0,1': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {'0,1,0;0,1,1': Rational(1,1), '1,0,0;1,0,1': Rational(1,1)},
                            {'0,0,1;0,2,0': Rational(1,1), '0,0,1;2,0,0': Rational(1,1)},
                            {'0,0,1;0,0,2': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {
                                '0,1,0;0,3,0': Rational(1,1),
                                '0,1,0;2,1,0': Rational(1,1),
                                '1,0,0;1,2,0': Rational(1,1),
                                '1,0,0;3,0,0': Rational(1,1)
                            },
                            {'0,1,0;0,1,2': Rational(1,1), '1,0,0;1,0,2': Rational(1,1)},
                            {'0,0,1;0,2,1': Rational(1,1), '0,0,1;2,0,1': Rational(1,1)},
                            {'0,0,1;0,0,3': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {'0,2,0;0,0,1': Rational(1,1), '2,0,0;0,0,1': Rational(1,1)},
                            {'0,1,1;0,1,0': Rational(1,1), '1,0,1;1,0,0': Rational(1,1)},
                            {'0,0,2;0,0,1': Rational(1,1)}
                        ]
                    },
                    'rotation/D12d#/invariants/vector_pairs/2/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {
                                '0,3,0;0,1,0': Rational(1,1),
                                '1,2,0;1,0,0': Rational(1,1),
                                '2,1,0;0,1,0': Rational(1,1),
                                '3,0,0;1,0,0': Rational(1,1)
                            },
                            {'0,2,1;0,0,1': Rational(1,1), '2,0,1;0,0,1': Rational(1,1)},
                            {'0,1,2;0,1,0': Rational(1,1), '1,0,2;1,0,0': Rational(1,1)},
                            {'0,0,3;0,0,1': Rational(1,1)}
                        ]
                    }
                ]
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/D12d-S24.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'B',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E1',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E1',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E2',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E2',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E3',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E3',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E4',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E4',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E5',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E5',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E6',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E6',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E7',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E7',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E8',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E8',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E9',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E9',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E10',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E10',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E11',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E11',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 24], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 3},
                        {'irrep': 'E2', 'multiplicity': 1},
                        {'irrep': 'E11', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 7,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [3, 0, 6, 0, 6]},
                    'electric-toroidal': {'count': [0, 2, 0, 3, 0]},
                    'magnetic': {'count': [0, 5, 0, 6, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 3, 0, 3]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 24],
                        'numerator': [3, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 5, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 2]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 2, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 5, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 3]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [0, 5, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 5, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 5, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 5]
                    }
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 5},
                        {'irrep': 'E2', 'multiplicity': 3},
                        {'irrep': 'E4', 'multiplicity': 1},
                        {'irrep': 'E9', 'multiplicity': 2},
                        {'irrep': 'E11', 'multiplicity': 4}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 13,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [5, 0, 12, 0, 15]},
                    'electric-toroidal': {'count': [0, 4, 0, 9, 0]},
                    'magnetic': {'count': [0, 9, 0, 14, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 7, 0, 10]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 24],
                        'numerator': [5, 0, 7, 0, 3, 0, 0, 0, 0, 3, 0, 7, 0, 9, 0, 5, 0, 1, 0, 0, 1, 0, 5, 0, 4]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 4, 0, 5, 0, 1, 0, 0, 1, 0, 5, 0, 9, 0, 7, 0, 3, 0, 0, 0, 0, 3, 0, 7, 0, 5]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [0, 9, 0, 5, 0, 1, 0, 0, 1, 0, 5, 0, 9, 0, 7, 0, 3, 0, 0, 0, 0, 3, 0, 7]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 7, 0, 3, 0, 0, 0, 0, 3, 0, 7, 0, 9, 0, 5, 0, 1, 0, 0, 1, 0, 5, 0, 9]
                    }
                }
            }
        ]
    },
    'level_operators': [],
    'orbifold': {
        'G': 'rotation/D12d#/orbifold',
        'H': 'rotation/S24#/orbifold',
        'images': {
            'axial_even': {'reason': 'outside-the-catalogue', 'value': None},
            'axial_odd': {'reason': 'outside-the-catalogue', 'value': None},
            'polar_even': 'rotation/D12d#/orbifold',
            'polar_odd': 'rotation/D12d#/orbifold'
        }
    },
    'permutation_representations': 'rotation/D12d#/permutation_representations',
    'representative': 12,
    'schema': 'point-group-atlas/magnetic/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'C12', 'elements': [1, 2], 'sign': 1},
        {'class': 'C6', 'elements': [3, 4], 'sign': 1},
        {'class': 'C4', 'elements': [5, 6], 'sign': 1},
        {'class': 'C3', 'elements': [7, 8], 'sign': 1},
        {'class': 'C125', 'elements': [9, 10], 'sign': 1},
        {'class': 'C2', 'elements': [11], 'sign': 1},
        {
            'class': 'C2p',
            'elements': [12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
            'sign': -1
        },
        {'class': 'S24', 'elements': [24, 25], 'sign': 1},
        {'class': 'S8', 'elements': [26, 27], 'sign': 1},
        {'class': 'S245', 'elements': [28, 29], 'sign': 1},
        {'class': 'S247', 'elements': [30, 31], 'sign': 1},
        {'class': 'S83', 'elements': [32, 33], 'sign': 1},
        {'class': 'S2411', 'elements': [34, 35], 'sign': 1},
        {
            'class': 'sd',
            'elements': [36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47],
            'sign': -1
        }
    ],
    'splitting': [
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'A1',
            'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'A2',
            'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'B',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'B1',
            'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'B',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'B2',
            'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E1',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'E1',
            'terms': [
                {'corepresentation': '1E1', 'multiplicity': 1},
                {'corepresentation': '2E1', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E2',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E2',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'E2',
            'terms': [
                {'corepresentation': '1E2', 'multiplicity': 1},
                {'corepresentation': '2E2', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E3',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E3',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'E3',
            'terms': [
                {'corepresentation': '1E3', 'multiplicity': 1},
                {'corepresentation': '2E3', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E4',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E4',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'E4',
            'terms': [
                {'corepresentation': '1E4', 'multiplicity': 1},
                {'corepresentation': '2E4', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E5',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E5',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'E5',
            'terms': [
                {'corepresentation': '1E5', 'multiplicity': 1},
                {'corepresentation': '2E5', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E6',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E6',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'E6',
            'terms': [
                {'corepresentation': '1E6', 'multiplicity': 1},
                {'corepresentation': '2E6', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E7',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E7',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E7',
            'terms': [
                {'corepresentation': '1E7', 'multiplicity': 1},
                {'corepresentation': '2E7', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E8',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E8',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E8',
            'terms': [
                {'corepresentation': '1E8', 'multiplicity': 1},
                {'corepresentation': '2E8', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E9',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E9',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E9',
            'terms': [
                {'corepresentation': '1E9', 'multiplicity': 1},
                {'corepresentation': '2E9', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E10',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E10',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E10',
            'terms': [
                {'corepresentation': '1E10', 'multiplicity': 1},
                {'corepresentation': '2E10', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E11',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E11',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E11',
            'terms': [
                {'corepresentation': '1E11', 'multiplicity': 1},
                {'corepresentation': '2E11', 'multiplicity': 1}
            ]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'J_max': 10,
            'J_min': 0,
            'block_count': 121,
            'blocks': [
                {
                    'J': 0,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': 'B',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 1,
                    'corepresentation': '1E1',
                    'dim': 1,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': '2E1',
                    'dim': 1,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'corepresentation': '1E2',
                    'dim': 1,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'corepresentation': '2E2',
                    'dim': 1,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'corepresentation': '1E11',
                    'dim': 1,
                    'from': {'irrep': 'E11', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': '2E11',
                    'dim': 1,
                    'from': {'irrep': 'E11', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'B',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': '1E1',
                    'dim': 1,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'corepresentation': '2E1',
                    'dim': 1,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'corepresentation': '1E3',
                    'dim': 1,
                    'from': {'irrep': 'E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'corepresentation': '2E3',
                    'dim': 1,
                    'from': {'irrep': 'E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'corepresentation': '1E10',
                    'dim': 1,
                    'from': {'irrep': 'E10', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': '2E10',
                    'dim': 1,
                    'from': {'irrep': 'E10', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': '1E2',
                    'dim': 1,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': '2E2',
                    'dim': 1,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': '1E4',
                    'dim': 1,
                    'from': {'irrep': 'E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': '2E4',
                    'dim': 1,
                    'from': {'irrep': 'E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': '1E9',
                    'dim': 1,
                    'from': {'irrep': 'E9', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '2E9',
                    'dim': 1,
                    'from': {'irrep': 'E9', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '1E11',
                    'dim': 1,
                    'from': {'irrep': 'E11', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '2E11',
                    'dim': 1,
                    'from': {'irrep': 'E11', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'B',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '1E1',
                    'dim': 1,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'corepresentation': '2E1',
                    'dim': 1,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'corepresentation': '1E3',
                    'dim': 1,
                    'from': {'irrep': 'E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'corepresentation': '2E3',
                    'dim': 1,
                    'from': {'irrep': 'E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'corepresentation': '1E5',
                    'dim': 1,
                    'from': {'irrep': 'E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'corepresentation': '2E5',
                    'dim': 1,
                    'from': {'irrep': 'E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'corepresentation': '1E8',
                    'dim': 1,
                    'from': {'irrep': 'E8', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '2E8',
                    'dim': 1,
                    'from': {'irrep': 'E8', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '1E10',
                    'dim': 1,
                    'from': {'irrep': 'E10', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '2E10',
                    'dim': 1,
                    'from': {'irrep': 'E10', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'corepresentation': '1E2',
                    'dim': 1,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'corepresentation': '2E2',
                    'dim': 1,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'corepresentation': '1E4',
                    'dim': 1,
                    'from': {'irrep': 'E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'corepresentation': '2E4',
                    'dim': 1,
                    'from': {'irrep': 'E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'corepresentation': '1E6',
                    'dim': 1,
                    'from': {'irrep': 'E6', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'corepresentation': '2E6',
                    'dim': 1,
                    'from': {'irrep': 'E6', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'corepresentation': '1E7',
                    'dim': 1,
                    'from': {'irrep': 'E7', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '2E7',
                    'dim': 1,
                    'from': {'irrep': 'E7', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '1E9',
                    'dim': 1,
                    'from': {'irrep': 'E9', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '2E9',
                    'dim': 1,
                    'from': {'irrep': 'E9', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '1E11',
                    'dim': 1,
                    'from': {'irrep': 'E11', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '2E11',
                    'dim': 1,
                    'from': {'irrep': 'E11', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'B',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E1',
                    'dim': 1,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': '2E1',
                    'dim': 1,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': '1E3',
                    'dim': 1,
                    'from': {'irrep': 'E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': '2E3',
                    'dim': 1,
                    'from': {'irrep': 'E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': '1E5',
                    'dim': 1,
                    'from': {'irrep': 'E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': '2E5',
                    'dim': 1,
                    'from': {'irrep': 'E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': '1E6',
                    'dim': 1,
                    'from': {'irrep': 'E6', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '2E6',
                    'dim': 1,
                    'from': {'irrep': 'E6', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E7',
                    'dim': 1,
                    'from': {'irrep': 'E7', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 7}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': '2E7',
                    'dim': 1,
                    'from': {'irrep': 'E7', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -7}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': '1E8',
                    'dim': 1,
                    'from': {'irrep': 'E8', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '2E8',
                    'dim': 1,
                    'from': {'irrep': 'E8', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E10',
                    'dim': 1,
                    'from': {'irrep': 'E10', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '2E10',
                    'dim': 1,
                    'from': {'irrep': 'E10', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': '1E2',
                    'dim': 1,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': '2E2',
                    'dim': 1,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': '1E4',
                    'dim': 1,
                    'from': {'irrep': 'E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': '2E4',
                    'dim': 1,
                    'from': {'irrep': 'E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': '1E5',
                    'dim': 1,
                    'from': {'irrep': 'E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '2E5',
                    'dim': 1,
                    'from': {'irrep': 'E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E6',
                    'dim': 1,
                    'from': {'irrep': 'E6', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': '2E6',
                    'dim': 1,
                    'from': {'irrep': 'E6', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': '1E7',
                    'dim': 1,
                    'from': {'irrep': 'E7', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '2E7',
                    'dim': 1,
                    'from': {'irrep': 'E7', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E8',
                    'dim': 1,
                    'from': {'irrep': 'E8', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 8}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': '2E8',
                    'dim': 1,
                    'from': {'irrep': 'E8', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -8}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': '1E9',
                    'dim': 1,
                    'from': {'irrep': 'E9', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '2E9',
                    'dim': 1,
                    'from': {'irrep': 'E9', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E11',
                    'dim': 1,
                    'from': {'irrep': 'E11', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '2E11',
                    'dim': 1,
                    'from': {'irrep': 'E11', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'B',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E1',
                    'dim': 1,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': '2E1',
                    'dim': 1,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': '1E3',
                    'dim': 1,
                    'from': {'irrep': 'E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': '2E3',
                    'dim': 1,
                    'from': {'irrep': 'E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': '1E4',
                    'dim': 1,
                    'from': {'irrep': 'E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '2E4',
                    'dim': 1,
                    'from': {'irrep': 'E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E5',
                    'dim': 1,
                    'from': {'irrep': 'E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': '2E5',
                    'dim': 1,
                    'from': {'irrep': 'E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': '1E6',
                    'dim': 1,
                    'from': {'irrep': 'E6', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '2E6',
                    'dim': 1,
                    'from': {'irrep': 'E6', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E7',
                    'dim': 1,
                    'from': {'irrep': 'E7', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 7}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': '2E7',
                    'dim': 1,
                    'from': {'irrep': 'E7', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -7}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': '1E8',
                    'dim': 1,
                    'from': {'irrep': 'E8', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '2E8',
                    'dim': 1,
                    'from': {'irrep': 'E8', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E9',
                    'dim': 1,
                    'from': {'irrep': 'E9', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 9}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': '2E9',
                    'dim': 1,
                    'from': {'irrep': 'E9', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -9}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': '1E10',
                    'dim': 1,
                    'from': {'irrep': 'E10', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '2E10',
                    'dim': 1,
                    'from': {'irrep': 'E10', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': '1E2',
                    'dim': 1,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': '2E2',
                    'dim': 1,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': '1E3',
                    'dim': 1,
                    'from': {'irrep': 'E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '2E3',
                    'dim': 1,
                    'from': {'irrep': 'E3', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E4',
                    'dim': 1,
                    'from': {'irrep': 'E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': '2E4',
                    'dim': 1,
                    'from': {'irrep': 'E4', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': '1E5',
                    'dim': 1,
                    'from': {'irrep': 'E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '2E5',
                    'dim': 1,
                    'from': {'irrep': 'E5', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E6',
                    'dim': 1,
                    'from': {'irrep': 'E6', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': '2E6',
                    'dim': 1,
                    'from': {'irrep': 'E6', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': '1E7',
                    'dim': 1,
                    'from': {'irrep': 'E7', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '2E7',
                    'dim': 1,
                    'from': {'irrep': 'E7', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E8',
                    'dim': 1,
                    'from': {'irrep': 'E8', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 8}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': '2E8',
                    'dim': 1,
                    'from': {'irrep': 'E8', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -8}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': '1E9',
                    'dim': 1,
                    'from': {'irrep': 'E9', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '2E9',
                    'dim': 1,
                    'from': {'irrep': 'E9', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E10',
                    'dim': 1,
                    'from': {'irrep': 'E10', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 10}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': '2E10',
                    'dim': 1,
                    'from': {'irrep': 'E10', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -10}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': '1E11',
                    'dim': 1,
                    'from': {'irrep': 'E11', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '2E11',
                    'dim': 1,
                    'from': {'irrep': 'E11', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 1}],
                            'mu': 1
                        }
                    ]
                }
            ],
            'vector_count': 121
        },
        'from': 'rotation/D12d#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {
                '1E1': 0,
                '1E10': 0,
                '1E11': 0,
                '1E2': 0,
                '1E3': 0,
                '1E4': 0,
                '1E5': 0,
                '1E6': 0,
                '1E7': 0,
                '1E8': 0,
                '1E9': 0,
                '2E1': 0,
                '2E10': 0,
                '2E11': 0,
                '2E2': 0,
                '2E3': 0,
                '2E4': 0,
                '2E5': 0,
                '2E6': 0,
                '2E7': 0,
                '2E8': 0,
                '2E9': 0,
                'A': 1,
                'B': 0
            },
            {
                '1E1': 0,
                '1E10': 0,
                '1E11': 1,
                '1E2': 0,
                '1E3': 0,
                '1E4': 0,
                '1E5': 0,
                '1E6': 0,
                '1E7': 0,
                '1E8': 0,
                '1E9': 0,
                '2E1': 0,
                '2E10': 0,
                '2E11': 1,
                '2E2': 0,
                '2E3': 0,
                '2E4': 0,
                '2E5': 0,
                '2E6': 0,
                '2E7': 0,
                '2E8': 0,
                '2E9': 0,
                'A': 1,
                'B': 0
            },
            {
                '1E1': 0,
                '1E10': 0,
                '1E11': 1,
                '1E2': 1,
                '1E3': 0,
                '1E4': 0,
                '1E5': 0,
                '1E6': 0,
                '1E7': 0,
                '1E8': 0,
                '1E9': 0,
                '2E1': 0,
                '2E10': 0,
                '2E11': 1,
                '2E2': 1,
                '2E3': 0,
                '2E4': 0,
                '2E5': 0,
                '2E6': 0,
                '2E7': 0,
                '2E8': 0,
                '2E9': 0,
                'A': 1,
                'B': 0
            },
            {
                '1E1': 0,
                '1E10': 0,
                '1E11': 1,
                '1E2': 1,
                '1E3': 0,
                '1E4': 0,
                '1E5': 0,
                '1E6': 0,
                '1E7': 0,
                '1E8': 0,
                '1E9': 1,
                '2E1': 0,
                '2E10': 0,
                '2E11': 1,
                '2E2': 1,
                '2E3': 0,
                '2E4': 0,
                '2E5': 0,
                '2E6': 0,
                '2E7': 0,
                '2E8': 0,
                '2E9': 1,
                'A': 1,
                'B': 0
            },
            {
                '1E1': 0,
                '1E10': 0,
                '1E11': 1,
                '1E2': 1,
                '1E3': 0,
                '1E4': 1,
                '1E5': 0,
                '1E6': 0,
                '1E7': 0,
                '1E8': 0,
                '1E9': 1,
                '2E1': 0,
                '2E10': 0,
                '2E11': 1,
                '2E2': 1,
                '2E3': 0,
                '2E4': 1,
                '2E5': 0,
                '2E6': 0,
                '2E7': 0,
                '2E8': 0,
                '2E9': 1,
                'A': 1,
                'B': 0
            },
            {
                '1E1': 0,
                '1E10': 0,
                '1E11': 1,
                '1E2': 1,
                '1E3': 0,
                '1E4': 1,
                '1E5': 0,
                '1E6': 0,
                '1E7': 1,
                '1E8': 0,
                '1E9': 1,
                '2E1': 0,
                '2E10': 0,
                '2E11': 1,
                '2E2': 1,
                '2E3': 0,
                '2E4': 1,
                '2E5': 0,
                '2E6': 0,
                '2E7': 1,
                '2E8': 0,
                '2E9': 1,
                'A': 1,
                'B': 0
            },
            {
                '1E1': 0,
                '1E10': 0,
                '1E11': 1,
                '1E2': 1,
                '1E3': 0,
                '1E4': 1,
                '1E5': 0,
                '1E6': 1,
                '1E7': 1,
                '1E8': 0,
                '1E9': 1,
                '2E1': 0,
                '2E10': 0,
                '2E11': 1,
                '2E2': 1,
                '2E3': 0,
                '2E4': 1,
                '2E5': 0,
                '2E6': 1,
                '2E7': 1,
                '2E8': 0,
                '2E9': 1,
                'A': 1,
                'B': 0
            }
        ],
        'u': [
            {
                '1E1': 0,
                '1E10': 0,
                '1E11': 0,
                '1E2': 0,
                '1E3': 0,
                '1E4': 0,
                '1E5': 0,
                '1E6': 0,
                '1E7': 0,
                '1E8': 0,
                '1E9': 0,
                '2E1': 0,
                '2E10': 0,
                '2E11': 0,
                '2E2': 0,
                '2E3': 0,
                '2E4': 0,
                '2E5': 0,
                '2E6': 0,
                '2E7': 0,
                '2E8': 0,
                '2E9': 0,
                'A': 0,
                'B': 1
            },
            {
                '1E1': 1,
                '1E10': 0,
                '1E11': 0,
                '1E2': 0,
                '1E3': 0,
                '1E4': 0,
                '1E5': 0,
                '1E6': 0,
                '1E7': 0,
                '1E8': 0,
                '1E9': 0,
                '2E1': 1,
                '2E10': 0,
                '2E11': 0,
                '2E2': 0,
                '2E3': 0,
                '2E4': 0,
                '2E5': 0,
                '2E6': 0,
                '2E7': 0,
                '2E8': 0,
                '2E9': 0,
                'A': 0,
                'B': 1
            },
            {
                '1E1': 1,
                '1E10': 1,
                '1E11': 0,
                '1E2': 0,
                '1E3': 0,
                '1E4': 0,
                '1E5': 0,
                '1E6': 0,
                '1E7': 0,
                '1E8': 0,
                '1E9': 0,
                '2E1': 1,
                '2E10': 1,
                '2E11': 0,
                '2E2': 0,
                '2E3': 0,
                '2E4': 0,
                '2E5': 0,
                '2E6': 0,
                '2E7': 0,
                '2E8': 0,
                '2E9': 0,
                'A': 0,
                'B': 1
            },
            {
                '1E1': 1,
                '1E10': 1,
                '1E11': 0,
                '1E2': 0,
                '1E3': 1,
                '1E4': 0,
                '1E5': 0,
                '1E6': 0,
                '1E7': 0,
                '1E8': 0,
                '1E9': 0,
                '2E1': 1,
                '2E10': 1,
                '2E11': 0,
                '2E2': 0,
                '2E3': 1,
                '2E4': 0,
                '2E5': 0,
                '2E6': 0,
                '2E7': 0,
                '2E8': 0,
                '2E9': 0,
                'A': 0,
                'B': 1
            },
            {
                '1E1': 1,
                '1E10': 1,
                '1E11': 0,
                '1E2': 0,
                '1E3': 1,
                '1E4': 0,
                '1E5': 0,
                '1E6': 0,
                '1E7': 0,
                '1E8': 1,
                '1E9': 0,
                '2E1': 1,
                '2E10': 1,
                '2E11': 0,
                '2E2': 0,
                '2E3': 1,
                '2E4': 0,
                '2E5': 0,
                '2E6': 0,
                '2E7': 0,
                '2E8': 1,
                '2E9': 0,
                'A': 0,
                'B': 1
            },
            {
                '1E1': 1,
                '1E10': 1,
                '1E11': 0,
                '1E2': 0,
                '1E3': 1,
                '1E4': 0,
                '1E5': 1,
                '1E6': 0,
                '1E7': 0,
                '1E8': 1,
                '1E9': 0,
                '2E1': 1,
                '2E10': 1,
                '2E11': 0,
                '2E2': 0,
                '2E3': 1,
                '2E4': 0,
                '2E5': 1,
                '2E6': 0,
                '2E7': 0,
                '2E8': 1,
                '2E9': 0,
                'A': 0,
                'B': 1
            },
            {
                '1E1': 1,
                '1E10': 1,
                '1E11': 0,
                '1E2': 0,
                '1E3': 1,
                '1E4': 0,
                '1E5': 1,
                '1E6': 1,
                '1E7': 0,
                '1E8': 1,
                '1E9': 0,
                '2E1': 1,
                '2E10': 1,
                '2E11': 0,
                '2E2': 0,
                '2E3': 1,
                '2E4': 0,
                '2E5': 1,
                '2E6': 1,
                '2E7': 0,
                '2E8': 1,
                '2E9': 0,
                'A': 0,
                'B': 1
            }
        ]
    },
    'subduction_o3': 'rotation/S24#/subduction_o3',
    'subgroup_lattice': {
        'lattice': 'rotation/D12d#/subgroup_lattice',
        'nodes': [
            {'magnetic_type': 'I', 'node': 'n00', 'record': 'rotation/C1#', 'symbol': 'C_1'},
            {'magnetic_type': 'I', 'node': 'n01', 'record': 'rotation/C2#', 'symbol': 'C_2'},
            {
                'magnetic_type': 'III',
                'node': 'n02',
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n03',
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {'magnetic_type': 'I', 'node': 'n04', 'record': 'rotation/C3#', 'symbol': 'C_3'},
            {'magnetic_type': 'I', 'node': 'n05', 'record': 'rotation/C4#', 'symbol': 'C_4'},
            {
                'magnetic_type': 'III',
                'node': 'n06',
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n07',
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {'magnetic_type': 'I', 'node': 'n08', 'record': 'rotation/C6#', 'symbol': 'C_6'},
            {
                'magnetic_type': 'III',
                'node': 'n09',
                'record': 'magnetic/D3-C3#',
                'symbol': 'D_3(C_3)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n10',
                'record': 'magnetic/C3v-C3#',
                'symbol': 'C_3v(C_3)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n11',
                'record': 'magnetic/D4-C4#',
                'symbol': 'D_4(C_4)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {'magnetic_type': 'I', 'node': 'n12', 'record': 'rotation/S8#', 'symbol': 'S_8'},
            {
                'magnetic_type': 'III',
                'node': 'n13',
                'record': 'magnetic/C4v-C4#',
                'symbol': 'C_4v(C_4)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {'magnetic_type': 'I', 'node': 'n14', 'record': 'rotation/C12#', 'symbol': 'C_12'},
            {
                'magnetic_type': 'III',
                'node': 'n15',
                'record': 'magnetic/D6-C6#',
                'symbol': 'D_6(C_6)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n16',
                'record': 'magnetic/C6v-C6#',
                'symbol': 'C_6v(C_6)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n17',
                'record': 'magnetic/D4d-S8#',
                'symbol': 'D_4d(S_8)',
                'unitary': {'member': 0, 'node': 'n12'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n18',
                'record': 'magnetic/D12-C12#',
                'symbol': 'D_12(C_12)',
                'unitary': {'member': 0, 'node': 'n14'}
            },
            {'magnetic_type': 'I', 'node': 'n19', 'record': 'rotation/S24#', 'symbol': 'S_24'},
            {
                'magnetic_type': 'III',
                'node': 'n20',
                'record': 'magnetic/C12v-C12#',
                'symbol': 'C_12v(C_12)',
                'unitary': {'member': 0, 'node': 'n14'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n21',
                'record': 'magnetic/D12d-S24#',
                'symbol': 'D_12d(S_24)',
                'unitary': {'member': 0, 'node': 'n19'}
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A',
            'symmetrized_cube': [{'corepresentation': 'A', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'B',
            'symmetrized_cube': [{'corepresentation': 'B', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E1',
            'symmetrized_cube': [{'corepresentation': '1E3', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E2', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E1',
            'symmetrized_cube': [{'corepresentation': '2E3', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E2', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E2',
            'symmetrized_cube': [{'corepresentation': '1E6', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E4', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E2',
            'symmetrized_cube': [{'corepresentation': '2E6', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E4', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E3',
            'symmetrized_cube': [{'corepresentation': '1E9', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E6', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E3',
            'symmetrized_cube': [{'corepresentation': '2E9', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E6', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E4',
            'symmetrized_cube': [{'corepresentation': 'B', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E8', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E4',
            'symmetrized_cube': [{'corepresentation': 'B', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E8', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E5',
            'symmetrized_cube': [{'corepresentation': '2E9', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E10', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E5',
            'symmetrized_cube': [{'corepresentation': '1E9', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E10', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E6',
            'symmetrized_cube': [{'corepresentation': '2E6', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'B', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E6',
            'symmetrized_cube': [{'corepresentation': '1E6', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'B', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E7',
            'symmetrized_cube': [{'corepresentation': '2E3', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E10', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E7',
            'symmetrized_cube': [{'corepresentation': '1E3', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E10', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E8',
            'symmetrized_cube': [{'corepresentation': 'A', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E8', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E8',
            'symmetrized_cube': [{'corepresentation': 'A', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E8', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E9',
            'symmetrized_cube': [{'corepresentation': '1E3', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E6', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E9',
            'symmetrized_cube': [{'corepresentation': '2E3', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E6', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E10',
            'symmetrized_cube': [{'corepresentation': '1E6', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E4', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E10',
            'symmetrized_cube': [{'corepresentation': '2E6', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E4', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E11',
            'symmetrized_cube': [{'corepresentation': '1E9', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E2', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E11',
            'symmetrized_cube': [{'corepresentation': '2E9', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E2', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'rotation/S24#/character_table/irreps',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'B',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E1',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E2',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E2',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E3',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E3',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E4',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E4',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E5',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E5',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E6',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E6',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E7',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E7',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E8',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E8',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E9',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E9',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E10',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E10',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E11',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E11',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 24], 'numerator': [1]},
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 19, '1,3': 0, '2,1': 0, '2,2': 35, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 11, '1,2': 19, '1,3': 26, '2,1': 19, '2,2': 35, '3,1': 26},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 19, '2,2': 35, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 8, '1,2': 0, '1,3': 20, '2,1': 0, '2,2': 35, '3,1': 20},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [3, 2, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 2, 3]
                },
                'axial_odd': {
                    'denominator': [1, 2, 24],
                    'numerator': [3, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [3, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 5, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 2]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [3, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 5, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 2]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 39, '1,3': 0, '2,1': 0, '2,2': 74, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 21, '1,2': 39, '1,3': 57, '2,1': 39, '2,2': 74, '3,1': 57},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 39, '2,2': 74, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 16, '1,2': 0, '1,3': 47, '2,1': 0, '2,2': 74, '3,1': 47},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [5, 4, 7, 5, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 5, 7, 4, 5]
                },
                'axial_odd': {
                    'denominator': [1, 2, 24],
                    'numerator': [5, 4, 3, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 3, 4]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [5, 0, 7, 0, 3, 0, 0, 0, 0, 3, 0, 7, 0, 9, 0, 5, 0, 1, 0, 0, 1, 0, 5, 0, 4]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [5, 0, 7, 0, 3, 0, 0, 0, 0, 3, 0, 7, 0, 9, 0, 5, 0, 1, 0, 0, 1, 0, 5, 0, 4]
                }
            }
        }
    ]
}
