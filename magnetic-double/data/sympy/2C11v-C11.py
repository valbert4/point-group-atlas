# 2C11v-C11 (2C_11v(C_11)): data/json/2C11v-C11.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': True,
            'class': 'sv',
            'element_order': 2,
            'inverse_class': 'sv',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'bsv',
            'element_order': 2,
            'inverse_class': 'bsv',
            'power_map': 'E'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': [
            'A',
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
            'A11h',
            '1E1h',
            '2E1h',
            '1E3h',
            '2E3h',
            '1E5h',
            '2E5h',
            '1E7h',
            '2E7h',
            '1E9h',
            '2E9h'
        ],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': 'A11h',
                'couplings': [
                    {
                        'c': 'A11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': 'A11h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': 'A11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': 'A11h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': 'A11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': 'A11h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': 'A11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': 'A11h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': 'A11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': 'A11h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/57/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': 'A11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/62/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/65/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': 'A11h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/66/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/70/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/71/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': 'A11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/72/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/73/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/74/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/75/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/76/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': 'A11h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/77/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/78/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/79/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': 'A11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/80/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/81/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/82/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/83/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/84/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/85/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/86/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/87/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': 'A11h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/88/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/89/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/90/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/91/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': 'A11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/92/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/93/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/94/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/95/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/96/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/97/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/98/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': 'A11h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/99/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': 'A11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/100/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/101/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/102/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/103/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/104/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/105/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/106/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/107/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/108/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/109/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': 'A11h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/110/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/111/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': 'A11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/112/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/113/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/114/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/115/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/116/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/117/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/118/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/119/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/120/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A11h',
                'b': 'A11h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/121/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A11h',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/122/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A11h',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/123/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A11h',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/124/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A11h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/125/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A11h',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/126/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A11h',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/127/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A11h',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/128/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A11h',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/129/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A11h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/130/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A11h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/131/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/132/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/133/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/134/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/135/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/136/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/137/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/138/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/139/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/140/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/141/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/142/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/143/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/144/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/145/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/146/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/147/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/148/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/149/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/150/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/151/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/152/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/153/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/154/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/155/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/156/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/157/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/158/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/159/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/160/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/161/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/162/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/163/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/164/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/165/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/166/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/167/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/168/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/169/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/170/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/171/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/172/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/173/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/174/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/175/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/176/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/177/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/178/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/179/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/180/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/181/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/182/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/183/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/184/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/185/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11#/clebsch_gordan/products/186/couplings/0',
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
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1)
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,11)) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,11)) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(6,11)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,11)) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,11)) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,11)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,11)) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,11)) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(8,11)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,11)) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,11)) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,11)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,11)) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,11)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,11)) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11)))
            ]
        ],
        'classes': [
            ['E'],
            ['bE'],
            ['C11'],
            ['bC11'],
            ['C112'],
            ['bC112'],
            ['C113'],
            ['bC113'],
            ['C114'],
            ['bC114'],
            ['C115'],
            ['bC115'],
            ['C116'],
            ['bC116'],
            ['C117'],
            ['bC117'],
            ['C118'],
            ['bC118'],
            ['C119'],
            ['bC119'],
            ['C1110'],
            ['bC1110']
        ],
        'rows': [
            ['A11h'],
            ['1E1h'],
            ['2E1h'],
            ['1E3h'],
            ['2E3h'],
            ['1E5h'],
            ['2E5h'],
            ['1E7h'],
            ['2E7h'],
            ['1E9h'],
            ['2E9h']
        ]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A11h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E1h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E1h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E3h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E3h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E5h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E5h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E7h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E7h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E9h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E9h'
        }
    ],
    'frame': 'magnetic/C11v-C11#/frame',
    'fusion': {
        'corepresentations': [
            'A',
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
            'A11h',
            '1E1h',
            '2E1h',
            '1E3h',
            '2E3h',
            '1E5h',
            '2E5h',
            '1E7h',
            '2E7h',
            '1E9h',
            '2E9h'
        ],
        'products': [
            {'a': 'A', 'b': 'A11h', 'terms': [{'corepresentation': 'A11h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E1h', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E1h', 'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E3h', 'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E3h', 'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E5h', 'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E5h', 'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E7h', 'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E7h', 'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E9h', 'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E9h', 'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]},
            {
                'a': '1E1',
                'b': 'A11h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E9h',
                'terms': [{'corepresentation': 'A11h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': 'A11h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E9h',
                'terms': [{'corepresentation': 'A11h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': 'A11h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '1E7h',
                'terms': [{'corepresentation': 'A11h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': 'A11h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '2E7h',
                'terms': [{'corepresentation': 'A11h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': 'A11h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E5h',
                'terms': [{'corepresentation': 'A11h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': 'A11h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E5h',
                'terms': [{'corepresentation': 'A11h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': 'A11h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E3h',
                'terms': [{'corepresentation': 'A11h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': 'A11h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E3h',
                'terms': [{'corepresentation': 'A11h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': 'A11h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E1h',
                'terms': [{'corepresentation': 'A11h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': 'A11h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E1h',
                'terms': [{'corepresentation': 'A11h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {'a': 'A11h', 'b': 'A11h', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': 'A11h',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': 'A11h',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': 'A11h',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': 'A11h',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': 'A11h',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': 'A11h',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': 'A11h',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': 'A11h',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': 'A11h',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': 'A11h',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {'a': '1E1h', 'b': '2E1h', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': '1E1h',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {'a': '1E3h', 'b': '2E3h', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': '1E3h',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {'a': '1E5h', 'b': '2E5h', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': '1E5h',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {'a': '1E7h', 'b': '2E7h', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': '1E7h',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {'a': '1E9h', 'b': '2E9h', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': '2E9h',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'double/2C11v#',
        'H': 'double/2C11#',
        'abstract_type': 'Dih(44)',
        'centralizer': {'normalizer_index': 44, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/C11v-C11#',
        'gap_smallgroup_id': [44, 3],
        'hermann_mauguin': "^d11m'",
        'magnetic_type': 'III',
        'node': 'n04',
        'normalizer': {'index': 8, 'symbol': "2D_22h1'"},
        'symbol': '2C_11v(C_11)'
    },
    'level_operators': [],
    'monomorphism': {
        'map': [0, 1, 2, 3, 6, 7, 10, 11, 14, 15, 18, 19, 20, 21, 16, 17, 12, 13, 8, 9, 4, 5]
    },
    'representative': 22,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C11', 'elements': [2, 4], 'sign': 1},
        {'class': 'bC11', 'elements': [3, 5], 'sign': 1},
        {'class': 'C112', 'elements': [6, 8], 'sign': 1},
        {'class': 'bC112', 'elements': [7, 9], 'sign': 1},
        {'class': 'C113', 'elements': [10, 12], 'sign': 1},
        {'class': 'bC113', 'elements': [11, 13], 'sign': 1},
        {'class': 'C114', 'elements': [14, 16], 'sign': 1},
        {'class': 'bC114', 'elements': [15, 17], 'sign': 1},
        {'class': 'C115', 'elements': [18, 20], 'sign': 1},
        {'class': 'bC115', 'elements': [19, 21], 'sign': 1},
        {
            'class': 'sv',
            'elements': [22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42],
            'sign': -1
        },
        {
            'class': 'bsv',
            'elements': [23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43],
            'sign': -1
        }
    ],
    'splitting': [
        {
            'irrep': 'E1h',
            'terms': [
                {'corepresentation': '1E1h', 'multiplicity': 1},
                {'corepresentation': '2E1h', 'multiplicity': 1}
            ]
        },
        {
            'irrep': 'E3h',
            'terms': [
                {'corepresentation': '1E3h', 'multiplicity': 1},
                {'corepresentation': '2E3h', 'multiplicity': 1}
            ]
        },
        {
            'irrep': 'E5h',
            'terms': [
                {'corepresentation': '1E5h', 'multiplicity': 1},
                {'corepresentation': '2E5h', 'multiplicity': 1}
            ]
        },
        {
            'irrep': 'E7h',
            'terms': [
                {'corepresentation': '1E7h', 'multiplicity': 1},
                {'corepresentation': '2E7h', 'multiplicity': 1}
            ]
        },
        {
            'irrep': 'E9h',
            'terms': [
                {'corepresentation': '1E9h', 'multiplicity': 1},
                {'corepresentation': '2E9h', 'multiplicity': 1}
            ]
        },
        {'irrep': '1E11h', 'terms': [{'corepresentation': 'A11h', 'multiplicity': 2}]}
    ],
    'subduction_corepresentations': {
        'g': [
            {
                '1E1h': 1,
                '1E3h': 0,
                '1E5h': 0,
                '1E7h': 0,
                '1E9h': 0,
                '2E1h': 1,
                '2E3h': 0,
                '2E5h': 0,
                '2E7h': 0,
                '2E9h': 0,
                'A11h': 0
            },
            {
                '1E1h': 1,
                '1E3h': 1,
                '1E5h': 0,
                '1E7h': 0,
                '1E9h': 0,
                '2E1h': 1,
                '2E3h': 1,
                '2E5h': 0,
                '2E7h': 0,
                '2E9h': 0,
                'A11h': 0
            },
            {
                '1E1h': 1,
                '1E3h': 1,
                '1E5h': 1,
                '1E7h': 0,
                '1E9h': 0,
                '2E1h': 1,
                '2E3h': 1,
                '2E5h': 1,
                '2E7h': 0,
                '2E9h': 0,
                'A11h': 0
            },
            {
                '1E1h': 1,
                '1E3h': 1,
                '1E5h': 1,
                '1E7h': 1,
                '1E9h': 0,
                '2E1h': 1,
                '2E3h': 1,
                '2E5h': 1,
                '2E7h': 1,
                '2E9h': 0,
                'A11h': 0
            },
            {
                '1E1h': 1,
                '1E3h': 1,
                '1E5h': 1,
                '1E7h': 1,
                '1E9h': 1,
                '2E1h': 1,
                '2E3h': 1,
                '2E5h': 1,
                '2E7h': 1,
                '2E9h': 1,
                'A11h': 0
            },
            {
                '1E1h': 1,
                '1E3h': 1,
                '1E5h': 1,
                '1E7h': 1,
                '1E9h': 1,
                '2E1h': 1,
                '2E3h': 1,
                '2E5h': 1,
                '2E7h': 1,
                '2E9h': 1,
                'A11h': 2
            },
            {
                '1E1h': 1,
                '1E3h': 1,
                '1E5h': 1,
                '1E7h': 1,
                '1E9h': 2,
                '2E1h': 1,
                '2E3h': 1,
                '2E5h': 1,
                '2E7h': 1,
                '2E9h': 2,
                'A11h': 2
            }
        ],
        'twoJ_max': 13,
        'u': [
            {
                '1E1h': 1,
                '1E3h': 0,
                '1E5h': 0,
                '1E7h': 0,
                '1E9h': 0,
                '2E1h': 1,
                '2E3h': 0,
                '2E5h': 0,
                '2E7h': 0,
                '2E9h': 0,
                'A11h': 0
            },
            {
                '1E1h': 1,
                '1E3h': 1,
                '1E5h': 0,
                '1E7h': 0,
                '1E9h': 0,
                '2E1h': 1,
                '2E3h': 1,
                '2E5h': 0,
                '2E7h': 0,
                '2E9h': 0,
                'A11h': 0
            },
            {
                '1E1h': 1,
                '1E3h': 1,
                '1E5h': 1,
                '1E7h': 0,
                '1E9h': 0,
                '2E1h': 1,
                '2E3h': 1,
                '2E5h': 1,
                '2E7h': 0,
                '2E9h': 0,
                'A11h': 0
            },
            {
                '1E1h': 1,
                '1E3h': 1,
                '1E5h': 1,
                '1E7h': 1,
                '1E9h': 0,
                '2E1h': 1,
                '2E3h': 1,
                '2E5h': 1,
                '2E7h': 1,
                '2E9h': 0,
                'A11h': 0
            },
            {
                '1E1h': 1,
                '1E3h': 1,
                '1E5h': 1,
                '1E7h': 1,
                '1E9h': 1,
                '2E1h': 1,
                '2E3h': 1,
                '2E5h': 1,
                '2E7h': 1,
                '2E9h': 1,
                'A11h': 0
            },
            {
                '1E1h': 1,
                '1E3h': 1,
                '1E5h': 1,
                '1E7h': 1,
                '1E9h': 1,
                '2E1h': 1,
                '2E3h': 1,
                '2E5h': 1,
                '2E7h': 1,
                '2E9h': 1,
                'A11h': 2
            },
            {
                '1E1h': 1,
                '1E3h': 1,
                '1E5h': 1,
                '1E7h': 1,
                '1E9h': 2,
                '2E1h': 1,
                '2E3h': 1,
                '2E5h': 1,
                '2E7h': 1,
                '2E9h': 2,
                'A11h': 2
            }
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/C11v-C11#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n09',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n09',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n04',
                'class_size': 11,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n04',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n04',
                'class_size': 11,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n04',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n04',
                'class_size': 11,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n04',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n06',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n05',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n09',
                'order': 11,
                'record': 'double/C11#',
                'symbol': 'C_11'
            },
            {
                'centralizer': 'n06',
                'class_size': 1,
                'covers': ['n01', 'n05'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n09',
                'order': 22,
                'record': 'double/2C11#',
                'symbol': '2C_11'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n02', 'n05'],
                'id': 'n07',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n09',
                'order': 22,
                'record': 'magnetic-double/C11v-C11#',
                'symbol': 'C_11v(C_11)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n03', 'n05'],
                'id': 'n08',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n09',
                'order': 22,
                'record': 'magnetic-double/C11v-C11#',
                'symbol': 'C_11v(C_11)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n04', 'n06', 'n07', 'n08'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n09',
                'order': 44,
                'record': 'magnetic-double/2C11v-C11#',
                'symbol': '2C_11v(C_11)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A11h',
            'symmetrized_cube': [{'corepresentation': 'A11h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E1h',
            'symmetrized_cube': [{'corepresentation': '1E3h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E1h',
            'symmetrized_cube': [{'corepresentation': '2E3h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E3h',
            'symmetrized_cube': [{'corepresentation': '1E9h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E3', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E3h',
            'symmetrized_cube': [{'corepresentation': '2E9h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E3', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E5h',
            'symmetrized_cube': [{'corepresentation': '2E7h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E5', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E5h',
            'symmetrized_cube': [{'corepresentation': '1E7h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E5', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E7h',
            'symmetrized_cube': [{'corepresentation': '2E1h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E4', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E7h',
            'symmetrized_cube': [{'corepresentation': '1E1h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E4', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E9h',
            'symmetrized_cube': [{'corepresentation': '1E5h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E2', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E9h',
            'symmetrized_cube': [{'corepresentation': '2E5h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E2', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2C11#/character_table/irreps',
    'vector_corepresentations': 'magnetic/C11v-C11#/corepresentations',
    'vector_products': 'magnetic/C11v-C11#/fusion'
}
