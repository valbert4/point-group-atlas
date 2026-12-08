# 2D12d-S24 (2D_12d(S_24)): data/json/2D12d-S24.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': True,
            'class': 'C2p',
            'element_order': 2,
            'inverse_class': 'C2p',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'sd',
            'element_order': 2,
            'inverse_class': 'sd',
            'power_map': 'E'
        }
    ],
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
            '2E11',
            '1E1h',
            '2E1h',
            '1E3h',
            '2E3h',
            '1E5h',
            '2E5h',
            '1E7h',
            '2E7h',
            '1E9h',
            '2E9h',
            '1E11h',
            '2E11h',
            '1E13h',
            '2E13h',
            '1E15h',
            '2E15h',
            '1E17h',
            '2E17h',
            '1E19h',
            '2E19h',
            '1E21h',
            '2E21h',
            '1E23h',
            '2E23h'
        ],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/1/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/2/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/3/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/4/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/5/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/6/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/7/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/8/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/57/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/62/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/65/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/66/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/70/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/71/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/72/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/73/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/74/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/75/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/76/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/77/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/78/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/79/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/80/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/81/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/82/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/83/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/84/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/85/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/86/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/87/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/88/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/89/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/90/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/91/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/92/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/93/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/94/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/95/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/96/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/97/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/98/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/99/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/100/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/101/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/102/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/103/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/104/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/105/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/106/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/107/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/108/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/109/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/110/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/111/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/112/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/113/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/114/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/115/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/116/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/117/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/118/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/119/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/120/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/121/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/122/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/123/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/124/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/125/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/126/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/127/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/128/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/129/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/130/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/131/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/132/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/133/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/134/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/135/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/136/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/137/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/138/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/139/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/140/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/141/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/142/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/143/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/144/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/145/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/146/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/147/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/148/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/149/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/150/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/151/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/152/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/153/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/154/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/155/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/156/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/157/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/158/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/159/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/160/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/161/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/162/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/163/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/164/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/165/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/166/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/167/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/168/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/169/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/170/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/171/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/172/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/173/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/174/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/175/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/176/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/177/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/178/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/179/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/180/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/181/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/182/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/183/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/184/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/185/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/186/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/187/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/188/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/189/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/190/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/191/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/192/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/193/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/194/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/195/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/196/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/197/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/198/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/199/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/200/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/201/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/202/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/203/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/204/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/205/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/206/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/207/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/208/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/209/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/210/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/211/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/212/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/213/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/214/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/215/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/216/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/217/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/218/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/219/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/220/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/221/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/222/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/223/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/224/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/225/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/226/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/227/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/228/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/229/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/230/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/231/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/232/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/233/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/234/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/235/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/236/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/237/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/238/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/239/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/240/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/241/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/242/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/243/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/244/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/245/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/246/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/247/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/248/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/249/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/250/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/251/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/252/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/253/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/254/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/255/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/256/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/257/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/258/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/259/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/260/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/261/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/262/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/263/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/264/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/265/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/266/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/267/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/268/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/269/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/270/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/271/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/272/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/273/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/274/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/275/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/276/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/277/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/278/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/279/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/280/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/281/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/282/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/283/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/284/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/285/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/286/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/287/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/288/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/289/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/290/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/291/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/292/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/293/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/294/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/295/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/296/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/297/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/298/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/299/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/300/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/301/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/302/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/303/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/304/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/305/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/306/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/307/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/308/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/309/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/310/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/311/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/312/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/313/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/314/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/315/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/316/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/317/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/318/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/319/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/320/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/321/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/322/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/323/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/324/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/325/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/326/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/327/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/328/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/329/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/330/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/331/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/332/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/333/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/334/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/335/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/336/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/337/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/338/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/339/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/340/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/341/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/342/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/343/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/344/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/345/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/346/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/347/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/348/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/349/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/350/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/351/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/352/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/353/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/354/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/355/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/356/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/357/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/358/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/359/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/360/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/361/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/362/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/363/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/364/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/365/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/366/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/367/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/368/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/369/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/370/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/371/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/372/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/373/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/374/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/375/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/376/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/377/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/378/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/379/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/380/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/381/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/382/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/383/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/384/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/385/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/386/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/387/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/388/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/389/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/390/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/391/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/392/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/393/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/394/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/395/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/396/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/397/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/398/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/399/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/400/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/401/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/402/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/403/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/404/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/405/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/406/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/407/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/408/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/409/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/410/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/411/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/412/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/413/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/414/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/415/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/416/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/417/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/418/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/419/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/420/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/421/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/422/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/423/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/424/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/425/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/426/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/427/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/428/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/429/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/430/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/431/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/432/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/433/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/434/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/435/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/436/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/437/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/438/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/439/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/440/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/441/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/442/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/443/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/444/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/445/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/446/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/447/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/448/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/449/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/450/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/451/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/452/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/453/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/454/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/455/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/456/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/457/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/458/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/459/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/460/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/461/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/462/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/463/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/464/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/465/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/466/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/467/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/468/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/469/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/470/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/471/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/472/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/473/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/474/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/475/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/476/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/477/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/478/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/479/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/480/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/481/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/482/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/483/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/484/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/485/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/486/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/487/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/488/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/489/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/490/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/491/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/492/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/493/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/494/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/495/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/496/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/497/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/498/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/499/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/500/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/501/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/502/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E10',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/503/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/504/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/505/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/506/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/507/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/508/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/509/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/510/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/511/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/512/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/513/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/514/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/515/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/516/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/517/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/518/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/519/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/520/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/521/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/522/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/523/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/524/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/525/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/526/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E10',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/527/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/528/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/529/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/530/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/531/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/532/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/533/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/534/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/535/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/536/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/537/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/538/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/539/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/540/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/541/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/542/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/543/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/544/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/545/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/546/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/547/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/548/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/549/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/550/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/551/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/552/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/553/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/554/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/555/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/556/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/557/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/558/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/559/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/560/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/561/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/562/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/563/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/564/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/565/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/566/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/567/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/568/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/569/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/570/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/571/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/572/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/573/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/574/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/575/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/576/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/577/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/578/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/579/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/580/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/581/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/582/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/583/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/584/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/585/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/586/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/587/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/588/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/589/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/590/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/591/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/592/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/593/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/594/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/595/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/596/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/597/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/598/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/599/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/600/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/601/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/602/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/603/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/604/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/605/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/606/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/607/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/608/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/609/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/610/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/611/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/612/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/613/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/614/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/615/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/616/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/617/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/618/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/619/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/620/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/621/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/622/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/623/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/624/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/625/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/626/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/627/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/628/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/629/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/630/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/631/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/632/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/633/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/634/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/635/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/636/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/637/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/638/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/639/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/640/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/641/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/642/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/643/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/644/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/645/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/646/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/647/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/648/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/649/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/650/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/651/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/652/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/653/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/654/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/655/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/656/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/657/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/658/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/659/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/660/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/661/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/662/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/663/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/664/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/665/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/666/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/667/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/668/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/669/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/670/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/671/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/672/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/673/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/674/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/675/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/676/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/677/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/678/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/679/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/680/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/681/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/682/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/683/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/684/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/685/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/686/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/687/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/688/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/689/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/690/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/691/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/692/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/693/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/694/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/695/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/696/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/697/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/698/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/699/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/700/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/701/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/702/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/703/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/704/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/705/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/706/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/707/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/708/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/709/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/710/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/711/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/712/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/713/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/714/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/715/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/716/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/717/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/718/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/719/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/720/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/721/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/722/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/723/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/724/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/725/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/726/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/727/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/728/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/729/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/730/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/731/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/732/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/733/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/734/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/735/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/736/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/737/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/738/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/739/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/740/couplings/0',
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
                        'pointer': 'double/2S24#/clebsch_gordan/products/741/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/742/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/743/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/744/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/745/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/746/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/747/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/748/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/749/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/750/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/751/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/752/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/753/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/754/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/755/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/756/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/757/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/758/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/759/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/760/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/761/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/762/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/763/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/764/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/765/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/766/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/767/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/768/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/769/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/770/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/771/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/772/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/773/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/774/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/775/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/776/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/777/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/778/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/779/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/780/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/781/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/782/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/783/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/784/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/785/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/786/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/787/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/788/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/789/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/790/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/791/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/792/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/793/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/794/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/795/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/796/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/797/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E13h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/798/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E13h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/799/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E13h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/800/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E13h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/801/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E13h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/802/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E13h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/803/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E13h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/804/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E13h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/805/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E13h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/806/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E13h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/807/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E13h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/808/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E13h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/809/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E13h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/810/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E13h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/811/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E13h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E10',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/812/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E13h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/813/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E13h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/814/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E13h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/815/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E13h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/816/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E13h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/817/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E13h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/818/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E13h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/819/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E13h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/820/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E15h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/821/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E15h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/822/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E15h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/823/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E15h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/824/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E15h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/825/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E15h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/826/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E15h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/827/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E15h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/828/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E15h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/829/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E15h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/830/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E15h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/831/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E15h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/832/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E15h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/833/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E15h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/834/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E15h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/835/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E15h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/836/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E15h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/837/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E15h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/838/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E15h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/839/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E17h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/840/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E17h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/841/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E17h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/842/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E17h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/843/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E17h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/844/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E17h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/845/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E17h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/846/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E17h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/847/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E17h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/848/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E17h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/849/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E17h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/850/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E17h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/851/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E17h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/852/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E17h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/853/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E17h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/854/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E19h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/855/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E19h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/856/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E19h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/857/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E19h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/858/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E19h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/859/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E19h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/860/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E19h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/861/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E19h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/862/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E19h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/863/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E19h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/864/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E19h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/865/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E21h',
                'b': '1E21h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/866/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E21h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/867/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E21h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/868/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E21h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/869/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E21h',
                'b': '2E21h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/870/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E21h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/871/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E21h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/872/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E23h',
                'b': '1E23h',
                'couplings': [
                    {
                        'c': '2E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/873/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E23h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/874/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E23h',
                'b': '2E23h',
                'couplings': [
                    {
                        'c': '1E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S24#/clebsch_gordan/products/875/couplings/0',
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,48)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,48)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,48)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,48)))
            ]
        ],
        'classes': [
            ['E'],
            ['bE'],
            ['C12'],
            ['bC12'],
            ['C6'],
            ['bC6'],
            ['C4'],
            ['bC4'],
            ['C3'],
            ['bC3'],
            ['C125'],
            ['bC125'],
            ['C2'],
            ['bC2'],
            ['C127'],
            ['bC127'],
            ['C32'],
            ['bC32'],
            ['C43'],
            ['bC43'],
            ['C65'],
            ['bC65'],
            ['C1211'],
            ['bC1211'],
            ['S24'],
            ['bS24'],
            ['S8'],
            ['bS8'],
            ['S245'],
            ['bS245'],
            ['S247'],
            ['bS247'],
            ['S83'],
            ['bS83'],
            ['S2411'],
            ['bS2411'],
            ['S2413'],
            ['bS2413'],
            ['S85'],
            ['bS85'],
            ['S2417'],
            ['bS2417'],
            ['S2419'],
            ['bS2419'],
            ['S87'],
            ['bS87'],
            ['S2423'],
            ['bS2423']
        ],
        'rows': [
            ['1E1h'],
            ['2E1h'],
            ['1E3h'],
            ['2E3h'],
            ['1E5h'],
            ['2E5h'],
            ['1E7h'],
            ['2E7h'],
            ['1E9h'],
            ['2E9h'],
            ['1E11h'],
            ['2E11h'],
            ['1E13h'],
            ['2E13h'],
            ['1E15h'],
            ['2E15h'],
            ['1E17h'],
            ['2E17h'],
            ['1E19h'],
            ['2E19h'],
            ['1E21h'],
            ['2E21h'],
            ['1E23h'],
            ['2E23h']
        ]
    },
    'corepresentations': [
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
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E11h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E11h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E13h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E13h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E15h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E15h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E17h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E17h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E19h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E19h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E21h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E21h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E23h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E23h'
        }
    ],
    'frame': 'magnetic/D12d-S24#/frame',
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
            '2E11',
            '1E1h',
            '2E1h',
            '1E3h',
            '2E3h',
            '1E5h',
            '2E5h',
            '1E7h',
            '2E7h',
            '1E9h',
            '2E9h',
            '1E11h',
            '2E11h',
            '1E13h',
            '2E13h',
            '1E15h',
            '2E15h',
            '1E17h',
            '2E17h',
            '1E19h',
            '2E19h',
            '1E21h',
            '2E21h',
            '1E23h',
            '2E23h'
        ],
        'products': [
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
                'a': 'A',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': 'A',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': 'A',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': 'A',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': 'A',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': 'A',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': 'A',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': 'A',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': 'A',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': 'A',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': 'A',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': 'A',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': 'A',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': 'A',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E10',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E10',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E11',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E23h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E21h', 'multiplicity': 1}]
            },
            {
                'a': '2E11',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E23h', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '2E23h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E23h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '2E21h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '1E21h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {'a': '1E5h', 'b': '2E5h', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': '1E5h',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '2E19h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '1E19h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {'a': '1E7h', 'b': '2E7h', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': '1E7h',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '2E17h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '1E17h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {'a': '1E9h', 'b': '2E9h', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': '1E9h',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '2E15h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '1E15h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '2E11h',
                'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '2E13h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '1E13h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '2E13h',
                'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E10', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '2E13h',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E13h',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {
                'a': '2E13h',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E10', 'multiplicity': 1}]
            },
            {
                'a': '2E13h',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '2E13h',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '2E13h',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '2E13h',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '2E13h',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '2E13h',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '2E13h',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '2E13h',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '1E15h',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '1E15h',
                'b': '2E15h',
                'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
            },
            {
                'a': '1E15h',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '1E15h',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {
                'a': '1E15h',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '1E15h',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '1E15h',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '1E15h',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {
                'a': '1E15h',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '1E15h',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '2E15h',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '2E15h',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {
                'a': '2E15h',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '2E15h',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '2E15h',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '2E15h',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '2E15h',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '2E15h',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '2E15h',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '1E17h',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '1E17h',
                'b': '2E17h',
                'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
            },
            {
                'a': '1E17h',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '1E17h',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {
                'a': '1E17h',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '1E17h',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '1E17h',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '1E17h',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {
                'a': '2E17h',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '2E17h',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {
                'a': '2E17h',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '2E17h',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '2E17h',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '2E17h',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '2E17h',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '1E19h',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '1E19h',
                'b': '2E19h',
                'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
            },
            {
                'a': '1E19h',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '1E19h',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {
                'a': '1E19h',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {
                'a': '1E19h',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '2E19h',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '2E19h',
                'b': '1E21h',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {
                'a': '2E19h',
                'b': '2E21h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '2E19h',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '2E19h',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '1E21h',
                'b': '1E21h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {
                'a': '1E21h',
                'b': '2E21h',
                'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
            },
            {
                'a': '1E21h',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '1E21h',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {
                'a': '2E21h',
                'b': '2E21h',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '2E21h',
                'b': '1E23h',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            },
            {
                'a': '2E21h',
                'b': '2E23h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '1E23h',
                'b': '1E23h',
                'terms': [{'corepresentation': '2E11', 'multiplicity': 1}]
            },
            {
                'a': '1E23h',
                'b': '2E23h',
                'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
            },
            {
                'a': '2E23h',
                'b': '2E23h',
                'terms': [{'corepresentation': '1E11', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'double/2D12d#',
        'H': 'double/2S24#',
        'abstract_type': 'Dih(96)',
        'centralizer': {'normalizer_index': 48, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D12d-S24#',
        'gap_smallgroup_id': [96, 6],
        'hermann_mauguin': "^d-242'm'",
        'magnetic_type': 'III',
        'node': 'n21',
        'normalizer': {'index': 4, 'symbol': "2D_24h1'"},
        'symbol': '2D_12d(S_24)',
        'symmetry_number': 'rotation/D12d#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 48},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 48}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 96,
                'terms': [
                    {'exponents': [0, 1, 1], 'value': Rational(-1,1)},
                    {'exponents': [48, 0, 0], 'value': Rational(1,1)}
                ]
            },
            'ring': 'double/2S24#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 24},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 24}
                    ],
                    'irrep': 'B',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 22
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 26
                        }
                    ],
                    'irrep': '1E1',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/1'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 22
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 26
                        }
                    ],
                    'irrep': '2E1',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/2'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 44}
                    ],
                    'irrep': '1E2',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/3'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 44}
                    ],
                    'irrep': '2E2',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/4'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 18
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 30
                        }
                    ],
                    'irrep': '1E3',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/5'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 18
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 30
                        }
                    ],
                    'irrep': '2E3',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/6'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 8},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 40}
                    ],
                    'irrep': '1E4',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/7'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 8},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 40}
                    ],
                    'irrep': '2E4',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/8'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 14
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 34
                        }
                    ],
                    'irrep': '1E5',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/9'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 14
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 34
                        }
                    ],
                    'irrep': '2E5',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/10'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 12},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 36}
                    ],
                    'irrep': '1E6',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/11'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 12},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 36}
                    ],
                    'irrep': '2E6',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/12'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 10
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 38
                        }
                    ],
                    'irrep': '1E7',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/13'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 10
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 38
                        }
                    ],
                    'irrep': '2E7',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/14'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 16},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 32}
                    ],
                    'irrep': '1E8',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/15'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 16},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 32}
                    ],
                    'irrep': '2E8',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/16'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 6
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 42
                        }
                    ],
                    'irrep': '1E9',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/17'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 6
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 42
                        }
                    ],
                    'irrep': '2E9',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/18'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 20},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 28}
                    ],
                    'irrep': '1E10',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/19'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 20},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 28}
                    ],
                    'irrep': '2E10',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/20'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 2
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 46
                        }
                    ],
                    'irrep': '1E11',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/21'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 2
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 46
                        }
                    ],
                    'irrep': '2E11',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/22'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 1}],
                            'degree': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 2}],
                            'degree': 47
                        }
                    ],
                    'irrep': '1E1h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/23'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 1}],
                            'degree': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 2}],
                            'degree': 47
                        }
                    ],
                    'irrep': '2E1h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/24'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 1}],
                            'degree': 3
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 2}],
                            'degree': 45
                        }
                    ],
                    'irrep': '1E3h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/25'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 1}],
                            'degree': 3
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 2}],
                            'degree': 45
                        }
                    ],
                    'irrep': '2E3h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/26'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 1}],
                            'degree': 5
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 2}],
                            'degree': 43
                        }
                    ],
                    'irrep': '1E5h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/27'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 1}],
                            'degree': 5
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 2}],
                            'degree': 43
                        }
                    ],
                    'irrep': '2E5h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/28'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 1}],
                            'degree': 7
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 2}],
                            'degree': 41
                        }
                    ],
                    'irrep': '1E7h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/29'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 1}],
                            'degree': 7
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 2}],
                            'degree': 41
                        }
                    ],
                    'irrep': '2E7h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/30'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 1}],
                            'degree': 9
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 2}],
                            'degree': 39
                        }
                    ],
                    'irrep': '1E9h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/31'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 1}],
                            'degree': 9
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 2}],
                            'degree': 39
                        }
                    ],
                    'irrep': '2E9h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/32'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 1}],
                            'degree': 11
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 2}],
                            'degree': 37
                        }
                    ],
                    'irrep': '1E11h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/33'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 1}],
                            'degree': 11
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 2}],
                            'degree': 37
                        }
                    ],
                    'irrep': '2E11h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/34'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 1}],
                            'degree': 13
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 2}],
                            'degree': 35
                        }
                    ],
                    'irrep': '1E13h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/35'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 1}],
                            'degree': 13
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 2}],
                            'degree': 35
                        }
                    ],
                    'irrep': '2E13h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/36'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 1}],
                            'degree': 15
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 2}],
                            'degree': 33
                        }
                    ],
                    'irrep': '1E15h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/37'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 1}],
                            'degree': 15
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 2}],
                            'degree': 33
                        }
                    ],
                    'irrep': '2E15h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/38'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 1}],
                            'degree': 17
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 2}],
                            'degree': 31
                        }
                    ],
                    'irrep': '1E17h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/39'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 1}],
                            'degree': 17
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 2}],
                            'degree': 31
                        }
                    ],
                    'irrep': '2E17h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/40'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 1}],
                            'degree': 19
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 2}],
                            'degree': 29
                        }
                    ],
                    'irrep': '1E19h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/41'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 1}],
                            'degree': 19
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 2}],
                            'degree': 29
                        }
                    ],
                    'irrep': '2E19h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/42'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 1}],
                            'degree': 21
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 2}],
                            'degree': 27
                        }
                    ],
                    'irrep': '1E21h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/43'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 1}],
                            'degree': 21
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 2}],
                            'degree': 27
                        }
                    ],
                    'irrep': '2E21h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/44'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 1}],
                            'degree': 23
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 2}],
                            'degree': 25
                        }
                    ],
                    'irrep': '1E23h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/45'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 1}],
                            'degree': 23
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 2}],
                            'degree': 25
                        }
                    ],
                    'irrep': '2E23h',
                    'module': 'double/2S24#/invariants/binary/semi_invariants/46'
                }
            ]
        },
        'molien': {'irreps': 'double/2S24#/invariants/molien/irreps', 'levels': []},
        'two_vectors': 'magnetic/D12d-S24#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D12d-S24#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D12d-S24.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E1h',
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
                'level': '2E1h',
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
                'level': '1E3h',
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
                'level': '2E3h',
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
                'level': '1E5h',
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
                'level': '2E5h',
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
                'level': '1E7h',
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
                'level': '2E7h',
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
                'level': '1E9h',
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
                'level': '2E9h',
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
                'level': '1E11h',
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
                'level': '2E11h',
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
                'level': '1E13h',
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
                'level': '2E13h',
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
                'level': '1E15h',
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
                'level': '2E15h',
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
                'level': '1E17h',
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
                'level': '2E17h',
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
                'level': '1E19h',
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
                'level': '2E19h',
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
                'level': '1E21h',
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
                'level': '2E21h',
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
                'level': '1E23h',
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
                'level': '2E23h',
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
                'dimension': 2,
                'kramers': False,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [{'irrep': 'A1', 'multiplicity': 2}, {'irrep': 'E11', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 4,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 0, 3, 0, 3]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 3, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 24],
                        'numerator': [2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 2]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3]
                    }
                }
            },
            {
                'dimension': 4,
                'kramers': False,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 4},
                        {'irrep': 'E2', 'multiplicity': 2},
                        {'irrep': 'E9', 'multiplicity': 1},
                        {'irrep': 'E11', 'multiplicity': 3}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 10,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [4, 0, 9, 0, 10]},
                    'electric-toroidal': {'count': [0, 3, 0, 6, 0]},
                    'magnetic': {'count': [0, 7, 0, 10, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 5, 0, 6]}
                },
                'series': {
                    'electric': {
                        'denominator': [2, 24],
                        'numerator': [4, 0, 5, 0, 1, 0, 0, 0, 0, 1, 0, 5, 0, 7, 0, 3, 0, 0, 0, 0, 0, 0, 3, 0, 3]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 3, 0, 3, 0, 0, 0, 0, 0, 0, 3, 0, 7, 0, 5, 0, 1, 0, 0, 0, 0, 1, 0, 5, 0, 4]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [0, 7, 0, 3, 0, 0, 0, 0, 0, 0, 3, 0, 7, 0, 5, 0, 1, 0, 0, 0, 0, 1, 0, 5]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 5, 0, 1, 0, 0, 0, 0, 1, 0, 5, 0, 7, 0, 3, 0, 0, 0, 0, 0, 0, 3, 0, 7]
                    }
                }
            }
        ]
    },
    'level_operators': [],
    'monomorphism': {
        'map': [
            0,
            1,
            2,
            3,
            6,
            7,
            10,
            11,
            14,
            15,
            18,
            19,
            22,
            23,
            20,
            21,
            16,
            17,
            12,
            13,
            8,
            9,
            4,
            5,
            48,
            49,
            52,
            53,
            56,
            57,
            60,
            61,
            64,
            65,
            68,
            69,
            70,
            71,
            66,
            67,
            62,
            63,
            58,
            59,
            54,
            55,
            50,
            51
        ]
    },
    'representative': 24,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C12', 'elements': [2, 4], 'sign': 1},
        {'class': 'bC12', 'elements': [3, 5], 'sign': 1},
        {'class': 'C6', 'elements': [6, 8], 'sign': 1},
        {'class': 'bC6', 'elements': [7, 9], 'sign': 1},
        {'class': 'C4', 'elements': [10, 12], 'sign': 1},
        {'class': 'bC4', 'elements': [11, 13], 'sign': 1},
        {'class': 'C3', 'elements': [14, 16], 'sign': 1},
        {'class': 'bC3', 'elements': [15, 17], 'sign': 1},
        {'class': 'C125', 'elements': [18, 20], 'sign': 1},
        {'class': 'bC125', 'elements': [19, 21], 'sign': 1},
        {'class': 'C2', 'elements': [22, 23], 'sign': 1},
        {
            'class': 'C2p',
            'elements': [24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47],
            'sign': -1
        },
        {'class': 'S24', 'elements': [48, 50], 'sign': 1},
        {'class': 'bS24', 'elements': [49, 51], 'sign': 1},
        {'class': 'S8', 'elements': [52, 54], 'sign': 1},
        {'class': 'bS8', 'elements': [53, 55], 'sign': 1},
        {'class': 'S245', 'elements': [56, 58], 'sign': 1},
        {'class': 'bS245', 'elements': [57, 59], 'sign': 1},
        {'class': 'S247', 'elements': [60, 62], 'sign': 1},
        {'class': 'bS247', 'elements': [61, 63], 'sign': 1},
        {'class': 'S83', 'elements': [64, 66], 'sign': 1},
        {'class': 'bS83', 'elements': [65, 67], 'sign': 1},
        {'class': 'S2411', 'elements': [68, 70], 'sign': 1},
        {'class': 'bS2411', 'elements': [69, 71], 'sign': 1},
        {
            'class': 'sd',
            'elements': [72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95],
            'sign': -1
        }
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2D12d#/spin_orbitals',
        'shells': [
            {
                'functions': ['s'],
                'l': 0,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 's', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 's', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A1'
                    }
                ],
                'shell': 's'
            },
            {
                'functions': ['p_x', 'p_y', 'p_z'],
                'l': 1,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': '1E23h',
                                'dim': 1,
                                'from': {'irrep': 'E23h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_z', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E23h',
                                'dim': 1,
                                'from': {'irrep': 'E23h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_z', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B2'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E21h',
                                'dim': 1,
                                'from': {'irrep': 'E21h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E21h',
                                'dim': 1,
                                'from': {'irrep': 'E21h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_x', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E23h',
                                'dim': 1,
                                'from': {'irrep': 'E23h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_x', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E23h',
                                'dim': 1,
                                'from': {'irrep': 'E23h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E1'
                    }
                ],
                'shell': 'p'
            },
            {
                'functions': ['d_z2', 'd_x2-y2', 'd_xy', 'd_yz', 'd_zx'],
                'l': 2,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_z2', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_z2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A1'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E3h',
                                'dim': 1,
                                'from': {'irrep': 'E3h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E3h',
                                'dim': 1,
                                'from': {'irrep': 'E3h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E5h',
                                'dim': 1,
                                'from': {'irrep': 'E5h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E5h',
                                'dim': 1,
                                'from': {'irrep': 'E5h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E2'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_yz', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1h',
                                'dim': 1,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E3h',
                                'dim': 1,
                                'from': {'irrep': 'E3h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E3h',
                                'dim': 1,
                                'from': {'irrep': 'E3h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_yz', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E11'
                    }
                ],
                'shell': 'd'
            },
            {
                'functions': ['f_z3', 'f_xz2', 'f_yz2', 'f_z(x2-y2)', 'f_xyz', 'f_x(x2-3y2)', 'f_y(3x2-y2)'],
                'l': 3,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': '1E23h',
                                'dim': 1,
                                'from': {'irrep': 'E23h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_z3', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E23h',
                                'dim': 1,
                                'from': {'irrep': 'E23h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_z3', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B2'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E21h',
                                'dim': 1,
                                'from': {'irrep': 'E21h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E21h',
                                'dim': 1,
                                'from': {'irrep': 'E21h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xz2', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E23h',
                                'dim': 1,
                                'from': {'irrep': 'E23h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xz2', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E23h',
                                'dim': 1,
                                'from': {'irrep': 'E23h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E1'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E17h',
                                'dim': 1,
                                'from': {'irrep': 'E17h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E17h',
                                'dim': 1,
                                'from': {'irrep': 'E17h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E19h',
                                'dim': 1,
                                'from': {'irrep': 'E19h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E19h',
                                'dim': 1,
                                'from': {'irrep': 'E19h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E3'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E19h',
                                'dim': 1,
                                'from': {'irrep': 'E19h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E19h',
                                'dim': 1,
                                'from': {'irrep': 'E19h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E21h',
                                'dim': 1,
                                'from': {'irrep': 'E21h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E21h',
                                'dim': 1,
                                'from': {'irrep': 'E21h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E10'
                    }
                ],
                'shell': 'f'
            }
        ]
    },
    'splitting': [
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E1h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E1h',
            'terms': [
                {'corepresentation': '1E1h', 'multiplicity': 1},
                {'corepresentation': '2E1h', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E3h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E3h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E3h',
            'terms': [
                {'corepresentation': '1E3h', 'multiplicity': 1},
                {'corepresentation': '2E3h', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E5h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E5h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E5h',
            'terms': [
                {'corepresentation': '1E5h', 'multiplicity': 1},
                {'corepresentation': '2E5h', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E7h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E7h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E7h',
            'terms': [
                {'corepresentation': '1E7h', 'multiplicity': 1},
                {'corepresentation': '2E7h', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E9h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E9h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E9h',
            'terms': [
                {'corepresentation': '1E9h', 'multiplicity': 1},
                {'corepresentation': '2E9h', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E11h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E11h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E11h',
            'terms': [
                {'corepresentation': '1E11h', 'multiplicity': 1},
                {'corepresentation': '2E11h', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E13h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E13h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E13h',
            'terms': [
                {'corepresentation': '1E13h', 'multiplicity': 1},
                {'corepresentation': '2E13h', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E15h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E15h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E15h',
            'terms': [
                {'corepresentation': '1E15h', 'multiplicity': 1},
                {'corepresentation': '2E15h', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E17h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E17h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E17h',
            'terms': [
                {'corepresentation': '1E17h', 'multiplicity': 1},
                {'corepresentation': '2E17h', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E19h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E19h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E19h',
            'terms': [
                {'corepresentation': '1E19h', 'multiplicity': 1},
                {'corepresentation': '2E19h', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E21h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E21h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E21h',
            'terms': [
                {'corepresentation': '1E21h', 'multiplicity': 1},
                {'corepresentation': '2E21h', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E23h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E23h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E23h',
            'terms': [
                {'corepresentation': '1E23h', 'multiplicity': 1},
                {'corepresentation': '2E23h', 'multiplicity': 1}
            ]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 132,
            'blocks': [
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 1,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E7h',
                    'dim': 1,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 1,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E7h',
                    'dim': 1,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E9h',
                    'dim': 1,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E9h',
                    'dim': 1,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 1,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E7h',
                    'dim': 1,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E9h',
                    'dim': 1,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E9h',
                    'dim': 1,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E11h',
                    'dim': 1,
                    'from': {'irrep': 'E11h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E11h',
                    'dim': 1,
                    'from': {'irrep': 'E11h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 1,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E7h',
                    'dim': 1,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E9h',
                    'dim': 1,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E9h',
                    'dim': 1,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E11h',
                    'dim': 1,
                    'from': {'irrep': 'E11h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E11h',
                    'dim': 1,
                    'from': {'irrep': 'E11h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E13h',
                    'dim': 1,
                    'from': {'irrep': 'E13h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E13h',
                    'dim': 1,
                    'from': {'irrep': 'E13h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 1,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E7h',
                    'dim': 1,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E9h',
                    'dim': 1,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E9h',
                    'dim': 1,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E11h',
                    'dim': 1,
                    'from': {'irrep': 'E11h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E11h',
                    'dim': 1,
                    'from': {'irrep': 'E11h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E13h',
                    'dim': 1,
                    'from': {'irrep': 'E13h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E13h',
                    'dim': 1,
                    'from': {'irrep': 'E13h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E15h',
                    'dim': 1,
                    'from': {'irrep': 'E15h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E15h',
                    'dim': 1,
                    'from': {'irrep': 'E15h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 1,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E7h',
                    'dim': 1,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E9h',
                    'dim': 1,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E9h',
                    'dim': 1,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E11h',
                    'dim': 1,
                    'from': {'irrep': 'E11h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E11h',
                    'dim': 1,
                    'from': {'irrep': 'E11h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E13h',
                    'dim': 1,
                    'from': {'irrep': 'E13h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E13h',
                    'dim': 1,
                    'from': {'irrep': 'E13h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E15h',
                    'dim': 1,
                    'from': {'irrep': 'E15h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E15h',
                    'dim': 1,
                    'from': {'irrep': 'E15h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E17h',
                    'dim': 1,
                    'from': {'irrep': 'E17h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E17h',
                    'dim': 1,
                    'from': {'irrep': 'E17h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 1,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E7h',
                    'dim': 1,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E9h',
                    'dim': 1,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E9h',
                    'dim': 1,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E11h',
                    'dim': 1,
                    'from': {'irrep': 'E11h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E11h',
                    'dim': 1,
                    'from': {'irrep': 'E11h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E13h',
                    'dim': 1,
                    'from': {'irrep': 'E13h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E13h',
                    'dim': 1,
                    'from': {'irrep': 'E13h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E15h',
                    'dim': 1,
                    'from': {'irrep': 'E15h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E15h',
                    'dim': 1,
                    'from': {'irrep': 'E15h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E17h',
                    'dim': 1,
                    'from': {'irrep': 'E17h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E17h',
                    'dim': 1,
                    'from': {'irrep': 'E17h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E19h',
                    'dim': 1,
                    'from': {'irrep': 'E19h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -19}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E19h',
                    'dim': 1,
                    'from': {'irrep': 'E19h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 19}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1h',
                    'dim': 1,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3h',
                    'dim': 1,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E7h',
                    'dim': 1,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E7h',
                    'dim': 1,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E9h',
                    'dim': 1,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E9h',
                    'dim': 1,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E11h',
                    'dim': 1,
                    'from': {'irrep': 'E11h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E11h',
                    'dim': 1,
                    'from': {'irrep': 'E11h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E13h',
                    'dim': 1,
                    'from': {'irrep': 'E13h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E13h',
                    'dim': 1,
                    'from': {'irrep': 'E13h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E15h',
                    'dim': 1,
                    'from': {'irrep': 'E15h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E15h',
                    'dim': 1,
                    'from': {'irrep': 'E15h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E17h',
                    'dim': 1,
                    'from': {'irrep': 'E17h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E17h',
                    'dim': 1,
                    'from': {'irrep': 'E17h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E19h',
                    'dim': 1,
                    'from': {'irrep': 'E19h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -19}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E19h',
                    'dim': 1,
                    'from': {'irrep': 'E19h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 19}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E21h',
                    'dim': 1,
                    'from': {'irrep': 'E21h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -21}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E21h',
                    'dim': 1,
                    'from': {'irrep': 'E21h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 21}],
                            'mu': 1
                        }
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2D12d#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            {
                '1E11h': 0,
                '1E13h': 0,
                '1E15h': 0,
                '1E17h': 0,
                '1E19h': 0,
                '1E1h': 1,
                '1E21h': 0,
                '1E23h': 0,
                '1E3h': 0,
                '1E5h': 0,
                '1E7h': 0,
                '1E9h': 0,
                '2E11h': 0,
                '2E13h': 0,
                '2E15h': 0,
                '2E17h': 0,
                '2E19h': 0,
                '2E1h': 1,
                '2E21h': 0,
                '2E23h': 0,
                '2E3h': 0,
                '2E5h': 0,
                '2E7h': 0,
                '2E9h': 0
            },
            {
                '1E11h': 0,
                '1E13h': 0,
                '1E15h': 0,
                '1E17h': 0,
                '1E19h': 0,
                '1E1h': 1,
                '1E21h': 0,
                '1E23h': 0,
                '1E3h': 1,
                '1E5h': 0,
                '1E7h': 0,
                '1E9h': 0,
                '2E11h': 0,
                '2E13h': 0,
                '2E15h': 0,
                '2E17h': 0,
                '2E19h': 0,
                '2E1h': 1,
                '2E21h': 0,
                '2E23h': 0,
                '2E3h': 1,
                '2E5h': 0,
                '2E7h': 0,
                '2E9h': 0
            },
            {
                '1E11h': 0,
                '1E13h': 0,
                '1E15h': 0,
                '1E17h': 0,
                '1E19h': 0,
                '1E1h': 1,
                '1E21h': 0,
                '1E23h': 0,
                '1E3h': 1,
                '1E5h': 1,
                '1E7h': 0,
                '1E9h': 0,
                '2E11h': 0,
                '2E13h': 0,
                '2E15h': 0,
                '2E17h': 0,
                '2E19h': 0,
                '2E1h': 1,
                '2E21h': 0,
                '2E23h': 0,
                '2E3h': 1,
                '2E5h': 1,
                '2E7h': 0,
                '2E9h': 0
            },
            {
                '1E11h': 0,
                '1E13h': 0,
                '1E15h': 0,
                '1E17h': 0,
                '1E19h': 0,
                '1E1h': 1,
                '1E21h': 0,
                '1E23h': 0,
                '1E3h': 1,
                '1E5h': 1,
                '1E7h': 1,
                '1E9h': 0,
                '2E11h': 0,
                '2E13h': 0,
                '2E15h': 0,
                '2E17h': 0,
                '2E19h': 0,
                '2E1h': 1,
                '2E21h': 0,
                '2E23h': 0,
                '2E3h': 1,
                '2E5h': 1,
                '2E7h': 1,
                '2E9h': 0
            },
            {
                '1E11h': 0,
                '1E13h': 0,
                '1E15h': 0,
                '1E17h': 0,
                '1E19h': 0,
                '1E1h': 1,
                '1E21h': 0,
                '1E23h': 0,
                '1E3h': 1,
                '1E5h': 1,
                '1E7h': 1,
                '1E9h': 1,
                '2E11h': 0,
                '2E13h': 0,
                '2E15h': 0,
                '2E17h': 0,
                '2E19h': 0,
                '2E1h': 1,
                '2E21h': 0,
                '2E23h': 0,
                '2E3h': 1,
                '2E5h': 1,
                '2E7h': 1,
                '2E9h': 1
            },
            {
                '1E11h': 1,
                '1E13h': 0,
                '1E15h': 0,
                '1E17h': 0,
                '1E19h': 0,
                '1E1h': 1,
                '1E21h': 0,
                '1E23h': 0,
                '1E3h': 1,
                '1E5h': 1,
                '1E7h': 1,
                '1E9h': 1,
                '2E11h': 1,
                '2E13h': 0,
                '2E15h': 0,
                '2E17h': 0,
                '2E19h': 0,
                '2E1h': 1,
                '2E21h': 0,
                '2E23h': 0,
                '2E3h': 1,
                '2E5h': 1,
                '2E7h': 1,
                '2E9h': 1
            },
            {
                '1E11h': 1,
                '1E13h': 1,
                '1E15h': 0,
                '1E17h': 0,
                '1E19h': 0,
                '1E1h': 1,
                '1E21h': 0,
                '1E23h': 0,
                '1E3h': 1,
                '1E5h': 1,
                '1E7h': 1,
                '1E9h': 1,
                '2E11h': 1,
                '2E13h': 1,
                '2E15h': 0,
                '2E17h': 0,
                '2E19h': 0,
                '2E1h': 1,
                '2E21h': 0,
                '2E23h': 0,
                '2E3h': 1,
                '2E5h': 1,
                '2E7h': 1,
                '2E9h': 1
            }
        ],
        'twoJ_max': 13,
        'u': [
            {
                '1E11h': 0,
                '1E13h': 0,
                '1E15h': 0,
                '1E17h': 0,
                '1E19h': 0,
                '1E1h': 0,
                '1E21h': 0,
                '1E23h': 1,
                '1E3h': 0,
                '1E5h': 0,
                '1E7h': 0,
                '1E9h': 0,
                '2E11h': 0,
                '2E13h': 0,
                '2E15h': 0,
                '2E17h': 0,
                '2E19h': 0,
                '2E1h': 0,
                '2E21h': 0,
                '2E23h': 1,
                '2E3h': 0,
                '2E5h': 0,
                '2E7h': 0,
                '2E9h': 0
            },
            {
                '1E11h': 0,
                '1E13h': 0,
                '1E15h': 0,
                '1E17h': 0,
                '1E19h': 0,
                '1E1h': 0,
                '1E21h': 1,
                '1E23h': 1,
                '1E3h': 0,
                '1E5h': 0,
                '1E7h': 0,
                '1E9h': 0,
                '2E11h': 0,
                '2E13h': 0,
                '2E15h': 0,
                '2E17h': 0,
                '2E19h': 0,
                '2E1h': 0,
                '2E21h': 1,
                '2E23h': 1,
                '2E3h': 0,
                '2E5h': 0,
                '2E7h': 0,
                '2E9h': 0
            },
            {
                '1E11h': 0,
                '1E13h': 0,
                '1E15h': 0,
                '1E17h': 0,
                '1E19h': 1,
                '1E1h': 0,
                '1E21h': 1,
                '1E23h': 1,
                '1E3h': 0,
                '1E5h': 0,
                '1E7h': 0,
                '1E9h': 0,
                '2E11h': 0,
                '2E13h': 0,
                '2E15h': 0,
                '2E17h': 0,
                '2E19h': 1,
                '2E1h': 0,
                '2E21h': 1,
                '2E23h': 1,
                '2E3h': 0,
                '2E5h': 0,
                '2E7h': 0,
                '2E9h': 0
            },
            {
                '1E11h': 0,
                '1E13h': 0,
                '1E15h': 0,
                '1E17h': 1,
                '1E19h': 1,
                '1E1h': 0,
                '1E21h': 1,
                '1E23h': 1,
                '1E3h': 0,
                '1E5h': 0,
                '1E7h': 0,
                '1E9h': 0,
                '2E11h': 0,
                '2E13h': 0,
                '2E15h': 0,
                '2E17h': 1,
                '2E19h': 1,
                '2E1h': 0,
                '2E21h': 1,
                '2E23h': 1,
                '2E3h': 0,
                '2E5h': 0,
                '2E7h': 0,
                '2E9h': 0
            },
            {
                '1E11h': 0,
                '1E13h': 0,
                '1E15h': 1,
                '1E17h': 1,
                '1E19h': 1,
                '1E1h': 0,
                '1E21h': 1,
                '1E23h': 1,
                '1E3h': 0,
                '1E5h': 0,
                '1E7h': 0,
                '1E9h': 0,
                '2E11h': 0,
                '2E13h': 0,
                '2E15h': 1,
                '2E17h': 1,
                '2E19h': 1,
                '2E1h': 0,
                '2E21h': 1,
                '2E23h': 1,
                '2E3h': 0,
                '2E5h': 0,
                '2E7h': 0,
                '2E9h': 0
            },
            {
                '1E11h': 0,
                '1E13h': 1,
                '1E15h': 1,
                '1E17h': 1,
                '1E19h': 1,
                '1E1h': 0,
                '1E21h': 1,
                '1E23h': 1,
                '1E3h': 0,
                '1E5h': 0,
                '1E7h': 0,
                '1E9h': 0,
                '2E11h': 0,
                '2E13h': 1,
                '2E15h': 1,
                '2E17h': 1,
                '2E19h': 1,
                '2E1h': 0,
                '2E21h': 1,
                '2E23h': 1,
                '2E3h': 0,
                '2E5h': 0,
                '2E7h': 0,
                '2E9h': 0
            },
            {
                '1E11h': 1,
                '1E13h': 1,
                '1E15h': 1,
                '1E17h': 1,
                '1E19h': 1,
                '1E1h': 0,
                '1E21h': 1,
                '1E23h': 1,
                '1E3h': 0,
                '1E5h': 0,
                '1E7h': 0,
                '1E9h': 0,
                '2E11h': 1,
                '2E13h': 1,
                '2E15h': 1,
                '2E17h': 1,
                '2E19h': 1,
                '2E1h': 0,
                '2E21h': 1,
                '2E23h': 1,
                '2E3h': 0,
                '2E5h': 0,
                '2E7h': 0,
                '2E9h': 0
            }
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D12d-S24#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n27',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n27',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n27',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n27',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n06',
                'class_size': 24,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n06',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n07',
                'class_size': 24,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n07',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n25',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n27',
                'order': 3,
                'record': 'double/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n25',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n27',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n06',
                'class_size': 12,
                'covers': ['n01', 'n02'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n12',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n07',
                'class_size': 12,
                'covers': ['n01', 'n03'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n13',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n25',
                'class_size': 1,
                'covers': ['n01', 'n04'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n27',
                'order': 6,
                'record': 'double/2C3#',
                'symbol': '2C_3'
            },
            {
                'centralizer': 'n01',
                'class_size': 8,
                'covers': ['n02', 'n04'],
                'id': 'n09',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n15',
                'order': 6,
                'record': 'magnetic-double/D3-C3#',
                'symbol': 'D_3(C_3)'
            },
            {
                'centralizer': 'n01',
                'class_size': 8,
                'covers': ['n03', 'n04'],
                'id': 'n10',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n16',
                'order': 6,
                'record': 'magnetic-double/C3v-C3#',
                'symbol': 'C_3v(C_3)'
            },
            {
                'centralizer': 'n25',
                'class_size': 1,
                'covers': ['n05'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n27',
                'order': 8,
                'record': 'double/2C4#',
                'symbol': '2C_4'
            },
            {
                'centralizer': 'n01',
                'class_size': 6,
                'covers': ['n05', 'n06'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n17',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n01',
                'class_size': 6,
                'covers': ['n05', 'n07'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n19',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n25',
                'class_size': 1,
                'covers': ['n05', 'n08'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n27',
                'order': 12,
                'record': 'double/2C6#',
                'symbol': '2C_6'
            },
            {
                'centralizer': 'n01',
                'class_size': 4,
                'covers': ['n06', 'n08', 'n09'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n21',
                'order': 12,
                'record': 'magnetic-double/2D3-C3#',
                'symbol': '2D_3(C_3)'
            },
            {
                'centralizer': 'n01',
                'class_size': 4,
                'covers': ['n07', 'n08', 'n10'],
                'id': 'n16',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n22',
                'order': 12,
                'record': 'magnetic-double/2C3v-C3#',
                'symbol': '2C_3v(C_3)'
            },
            {
                'centralizer': 'n01',
                'class_size': 3,
                'covers': ['n11', 'n12'],
                'id': 'n17',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n23',
                'order': 16,
                'record': 'magnetic-double/2D4-C4#',
                'symbol': '2D_4(C_4)'
            },
            {
                'centralizer': 'n25',
                'class_size': 1,
                'covers': ['n11'],
                'id': 'n18',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n27',
                'order': 16,
                'record': 'double/2S8#',
                'symbol': '2S_8'
            },
            {
                'centralizer': 'n01',
                'class_size': 3,
                'covers': ['n11', 'n13'],
                'id': 'n19',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n23',
                'order': 16,
                'record': 'magnetic-double/2C4v-C4#',
                'symbol': '2C_4v(C_4)'
            },
            {
                'centralizer': 'n25',
                'class_size': 1,
                'covers': ['n11', 'n14'],
                'id': 'n20',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n14',
                'normal': True,
                'normalizer': 'n27',
                'order': 24,
                'record': 'double/2C12#',
                'symbol': '2C_12'
            },
            {
                'centralizer': 'n01',
                'class_size': 2,
                'covers': ['n12', 'n14', 'n15'],
                'id': 'n21',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n24',
                'order': 24,
                'record': 'magnetic-double/2D6-C6#',
                'symbol': '2D_6(C_6)'
            },
            {
                'centralizer': 'n01',
                'class_size': 2,
                'covers': ['n13', 'n14', 'n16'],
                'id': 'n22',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n26',
                'order': 24,
                'record': 'magnetic-double/2C6v-C6#',
                'symbol': '2C_6v(C_6)'
            },
            {
                'centralizer': 'n01',
                'class_size': 3,
                'covers': ['n17', 'n18', 'n19'],
                'id': 'n23',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n23',
                'order': 32,
                'record': 'magnetic-double/2D4d-S8#',
                'symbol': '2D_4d(S_8)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n17', 'n20', 'n21'],
                'id': 'n24',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': True,
                'normalizer': 'n27',
                'order': 48,
                'record': 'magnetic-double/2D12-C12#',
                'symbol': '2D_12(C_12)'
            },
            {
                'centralizer': 'n25',
                'class_size': 1,
                'covers': ['n18', 'n20'],
                'id': 'n25',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n19',
                'normal': True,
                'normalizer': 'n27',
                'order': 48,
                'record': 'double/2S24#',
                'symbol': '2S_24'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n19', 'n20', 'n22'],
                'id': 'n26',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n20',
                'normal': True,
                'normalizer': 'n27',
                'order': 48,
                'record': 'magnetic-double/2C12v-C12#',
                'symbol': '2C_12v(C_12)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n23', 'n24', 'n25', 'n26'],
                'id': 'n27',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n21',
                'normal': True,
                'normalizer': 'n27',
                'order': 96,
                'record': 'magnetic-double/2D12d-S24#',
                'symbol': '2D_12d(S_24)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E1h',
            'symmetrized_cube': [{'corepresentation': '1E3h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E11', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E1h',
            'symmetrized_cube': [{'corepresentation': '2E3h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E11', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E3h',
            'symmetrized_cube': [{'corepresentation': '1E9h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E9', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E3h',
            'symmetrized_cube': [{'corepresentation': '2E9h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E9', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E5h',
            'symmetrized_cube': [{'corepresentation': '2E15h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E7', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E5h',
            'symmetrized_cube': [{'corepresentation': '1E15h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E7', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E7h',
            'symmetrized_cube': [{'corepresentation': '2E21h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E5', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E7h',
            'symmetrized_cube': [{'corepresentation': '1E21h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E5', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E9h',
            'symmetrized_cube': [{'corepresentation': '1E21h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E3', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E9h',
            'symmetrized_cube': [{'corepresentation': '2E21h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E3', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E11h',
            'symmetrized_cube': [{'corepresentation': '1E15h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E11h',
            'symmetrized_cube': [{'corepresentation': '2E15h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E13h',
            'symmetrized_cube': [{'corepresentation': '1E9h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E13h',
            'symmetrized_cube': [{'corepresentation': '2E9h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E15h',
            'symmetrized_cube': [{'corepresentation': '1E3h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E3', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E15h',
            'symmetrized_cube': [{'corepresentation': '2E3h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E3', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E17h',
            'symmetrized_cube': [{'corepresentation': '2E3h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E5', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E17h',
            'symmetrized_cube': [{'corepresentation': '1E3h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E5', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E19h',
            'symmetrized_cube': [{'corepresentation': '2E9h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E7', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E19h',
            'symmetrized_cube': [{'corepresentation': '1E9h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E7', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E21h',
            'symmetrized_cube': [{'corepresentation': '1E15h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E9', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E21h',
            'symmetrized_cube': [{'corepresentation': '2E15h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E9', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E23h',
            'symmetrized_cube': [{'corepresentation': '1E21h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E11', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E23h',
            'symmetrized_cube': [{'corepresentation': '2E21h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E11', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2S24#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D12d-S24#/corepresentations',
    'vector_products': 'magnetic/D12d-S24#/fusion',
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
            'level': '1E1h',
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
            'level': '2E1h',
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
            'level': '1E3h',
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
            'level': '2E3h',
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
            'level': '1E5h',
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
            'level': '2E5h',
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
            'level': '1E7h',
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
            'level': '2E7h',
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
            'level': '1E9h',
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
            'level': '2E9h',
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
            'level': '1E11h',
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
            'level': '2E11h',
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
            'level': '1E13h',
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
            'level': '2E13h',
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
            'level': '1E15h',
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
            'level': '2E15h',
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
            'level': '1E17h',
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
            'level': '2E17h',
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
            'level': '1E19h',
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
            'level': '2E19h',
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
            'level': '1E21h',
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
            'level': '2E21h',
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
            'level': '1E23h',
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
            'level': '2E23h',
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
                    'counts': {'1,1': 0, '1,2': 10, '1,3': 0, '2,1': 0, '2,2': 18, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 6, '1,2': 10, '1,3': 13, '2,1': 10, '2,2': 18, '3,1': 13},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 10, '2,2': 18, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 0, '1,3': 9, '2,1': 0, '2,2': 18, '3,1': 9},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2]
                },
                'axial_odd': {
                    'denominator': [1, 2, 24],
                    'numerator': [2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 29, '1,3': 0, '2,1': 0, '2,2': 54, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 16, '1,2': 29, '1,3': 41, '2,1': 29, '2,2': 54, '3,1': 41},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 29, '2,2': 54, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 12, '1,2': 0, '1,3': 33, '2,1': 0, '2,2': 54, '3,1': 33},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [4, 3, 5, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 5, 3, 4]
                },
                'axial_odd': {
                    'denominator': [1, 2, 24],
                    'numerator': [4, 3, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 3]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [4, 0, 5, 0, 1, 0, 0, 0, 0, 1, 0, 5, 0, 7, 0, 3, 0, 0, 0, 0, 0, 0, 3, 0, 3]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [4, 0, 5, 0, 1, 0, 0, 0, 0, 1, 0, 5, 0, 7, 0, 3, 0, 0, 0, 0, 0, 0, 3, 0, 3]
                }
            }
        }
    ]
}
